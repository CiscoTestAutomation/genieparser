"""Regression tests for folder discovery and empty-output execution."""

import json
import pathlib
import re
import tempfile
import textwrap
import unittest
from types import SimpleNamespace
from unittest.mock import patch

from pyats.aetest.steps import Steps
from pyats.aetest.signals import AEtestFailedSignal

from genie.libs.parser.utils import unittests as runner
from genie.metaparser.util.exceptions import SchemaEmptyParserError


class FolderBasedTestCase(unittest.TestCase):

    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = pathlib.Path(temporary.name)
        globals_patch = patch.object(runner, 'glo_values', SimpleNamespace())
        globals_patch.start()
        self.addCleanup(globals_patch.stop)
        self.discovery = runner.SuperFileBasedTesting()
        self.parser_test = runner.ParserTest(
            parameters={'_display_only_failed': False})


class TestFolderBasedDiscovery(FolderBasedTestCase):

    def create_parser(self, tokens=()):
        folder = self.root / 'iosxe'
        for token in tokens:
            folder /= token
        folder.mkdir(parents=True)
        (folder / 'show_probe.py').write_text(textwrap.dedent('''\
            from genie.metaparser import MetaParser

            class ShowProbe(MetaParser):
                schema = {'value': str}
                cli_command = 'show probe'

                def cli(self, output=None):
                    if output is None:
                        output = self.device.execute(self.cli_command)
                    return {'value': output.strip()} if output else {}
        '''))
        equal = folder / 'tests' / 'ShowProbe' / 'cli' / 'equal'
        equal.mkdir(parents=True)
        (equal / 'golden_output.txt').write_text('probe\n')
        (equal / 'golden_expected.py').write_text(
            "expected_output = {'value': 'probe'}\n")
        return equal

    def discover(self, class_name=None, token=None, show_missing=True):
        with patch.object(runner.aetest.loop, 'mark'):
            self.discovery.setup(
                _os='iosxe', _class=class_name, _token=token,
                _display_only_failed=False, _number=None,
                _external_folder=self.root,
                _show_missing_unittests=show_missing)
        return self.discovery.parsers['iosxe']

    def test_golden_and_generated_empty_run_without_empty_directory(self):
        equal = self.create_parser()
        data, = self.discover()
        steps = Steps()
        self.parser_test.test(data, steps)
        self.assertEqual(str(steps.result), 'passed')
        self.assertEqual(runner.glo_values.parserTotal, 2)
        self.assertEqual(runner.glo_values.parserPassed, 2)
        self.assertFalse((equal.parent / 'empty').exists())
        self.assertEqual(runner.glo_values.missingCount, 0)
        self.assertEqual(runner.glo_values.missingParsers, [])
        self.parser_test.cleanup(_show_missing_unittests=True)

    def test_class_filter_discovers_parser_without_empty_directory(self):
        self.create_parser()
        data, = self.discover(class_name='ShowProbe')
        self.assertEqual(data['local_class'].__name__, 'ShowProbe')
        self.assertTrue(runner.glo_values._class_exists)
        self.assertEqual(runner.glo_values.missingCount, 0)

    def test_token_filter_discovers_parser_without_empty_directory(self):
        self.create_parser(tokens=('c9300',))
        data, = self.discover(token='c9300')
        self.assertEqual(data['tokens'], ['c9300'])
        iterations = list(runner.ParserGenerator(None, [data]))
        self.assertEqual(iterations[0].uid, 'c9300 -> ShowProbe')

    def test_nonmatching_filters_exclude_parser(self):
        self.create_parser(tokens=('c9300',))
        self.assertEqual(self.discover(class_name='OtherParser'), [])
        self.assertEqual(self.discover(token='other_platform'), [])
        self.assertEqual(runner.glo_values.missingCount, 0)

    def test_missing_equal_still_reports_missing_unittests(self):
        equal = self.create_parser()
        for fixture in equal.iterdir():
            fixture.unlink()
        equal.rmdir()
        self.assertEqual(self.discover(), [])
        self.assertEqual(runner.glo_values.missingCount, 1)
        self.assertEqual(runner.glo_values.missingParsers,
                         [' iosxe -> ShowProbe'])
        with self.assertRaises(AEtestFailedSignal) as raised:
            self.parser_test.cleanup(_show_missing_unittests=True)
        self.assertEqual(str(raised.exception.result), 'failed')

    def test_display_only_failed_is_forwarded_to_empty_tests(self):
        self.create_parser()
        data, = self.discover()
        data['display_only_failed'] = True
        with patch.object(self.parser_test, 'test_golden'), \
                patch.object(self.parser_test, 'test_empty') as empty:
            self.parser_test.test(data, Steps())
        self.assertTrue(empty.call_args.args[-1])


class TestEmptyOutput(FolderBasedTestCase):

    def setUp(self):
        super().setUp()
        self.empty = self.root / 'empty'

    def make_parser(self, cli=None, outcomes=None):
        calls = []
        outcomes = outcomes or [SchemaEmptyParserError('empty output')]

        class ProbeParser:
            def __init__(self, device):
                self.device = device

            def cli(self, output=None):
                pass

            def parse(self, **arguments):
                self.cli(**arguments)
                calls.append((self.device.execute('show probe'),
                              self.device.expect('prompt'), arguments))
                outcome = outcomes[min(len(calls) - 1, len(outcomes) - 1)]
                if outcome is not None:
                    raise outcome
                return {}

        if cli is not None:
            ProbeParser.cli = cli
        return ProbeParser, calls

    def run_empty(self, parser):
        steps = Steps()
        self.parser_test.test_empty(steps, parser, 'iosxe', self.empty)
        return steps

    def fixture(self, name, output='', arguments=None):
        self.empty.mkdir(exist_ok=True)
        (self.empty / f'{name}_output.txt').write_text(output)
        if arguments is not None:
            (self.empty / f'{name}_arguments.json').write_text(
                json.dumps(arguments))

    def test_missing_directory_runs_one_generated_case(self):
        parser, calls = self.make_parser()
        steps = self.run_empty(parser)
        self.assertEqual(calls, [('', '', {})])
        self.assertEqual(str(steps.result), 'passed')
        self.assertIn('generated_empty_output', steps.details[0].name)
        self.assertEqual(runner.glo_values.parserTotal, 1)
        self.assertEqual(runner.glo_values.parserPassed, 1)
        self.assertFalse(self.empty.exists())

    def test_empty_directory_runs_generated_case(self):
        self.empty.mkdir()
        parser, calls = self.make_parser()
        self.run_empty(parser)
        self.assertEqual(calls, [('', '', {})])
        self.assertEqual(list(self.empty.iterdir()), [])

    def test_generated_case_propagates_attribute_error(self):
        def cli(self, output=None):
            match = re.match(r'^Header$', self.device.execute('show'))
            return match.groupdict()

        parser, _ = self.make_parser(cli=cli)
        with self.assertRaisesRegex(AttributeError, 'groupdict'):
            self.run_empty(parser)
        self.assertEqual(runner.glo_values.parserTotal, 1)
        self.assertEqual(runner.glo_values.parserPassed, 0)
        self.assertEqual(runner.glo_values.parserErrored, 1)

    def test_successful_parse_fails_generated_case(self):
        parser, _ = self.make_parser(outcomes=[None])
        self.assertEqual(str(self.run_empty(parser).result), 'failed')
        self.assertEqual(runner.glo_values.parserTotal, 1)
        self.assertEqual(runner.glo_values.parserFailed, 1)
        self.assertEqual(runner.glo_values.parserErrored, 0)

    def test_unexpected_exception_errors_generated_case(self):
        parser, _ = self.make_parser(outcomes=[ValueError('unexpected')])
        with self.assertRaisesRegex(ValueError, 'unexpected'):
            self.run_empty(parser)
        self.assertEqual(runner.glo_values.parserErrored, 1)
        self.assertEqual(runner.glo_values.parserPassed, 0)

    def test_generated_case_supplies_required_arguments(self):
        defaults = []

        def cli(self, interface, output=None, *, vrf, detail=False):
            defaults.append((interface, output, vrf, detail))

        parser, calls = self.make_parser(cli=cli)
        self.assertEqual(str(self.run_empty(parser).result), 'passed')
        self.assertEqual(calls[0][2], {'interface': '', 'vrf': ''})
        self.assertEqual(defaults, [('', None, '', False)])

    def test_generated_case_preserves_command_handling(self):
        def cli(self, command=None, output=None):
            pass

        parser, calls = self.make_parser(cli=cli)
        self.run_empty(parser)
        self.assertEqual(calls[0][2], {'command': ''})

    def test_fixtures_take_precedence_and_keep_arguments(self):
        def cli(self, vrf, output=None):
            pass

        self.fixture('custom', 'No entries', {'vrf': 'blue'})
        parser, calls = self.make_parser(cli=cli)
        steps = self.run_empty(parser)
        self.assertEqual(calls, [('No entries', 'No entries', {'vrf': 'blue'})])
        self.assertEqual(runner.glo_values.parserTotal, 1)
        self.assertNotIn('generated_empty_output', steps.details[0].name)

    def test_all_fixtures_run_after_a_pass(self):
        self.fixture('first')
        self.fixture('second', 'No entries')
        parser, calls = self.make_parser()
        self.assertEqual(str(self.run_empty(parser).result), 'passed')
        self.assertEqual(len(calls), 2)
        self.assertEqual(runner.glo_values.parserTotal, 2)
        self.assertEqual(runner.glo_values.parserPassed, 2)

    def test_later_fixtures_run_after_failure(self):
        self.fixture('first')
        self.fixture('second')
        parser, calls = self.make_parser(outcomes=[
            None, SchemaEmptyParserError('empty')])
        self.assertEqual(str(self.run_empty(parser).result), 'failed')
        self.assertEqual(len(calls), 2)
        self.assertEqual(runner.glo_values.parserFailed, 1)
        self.assertEqual(runner.glo_values.parserPassed, 1)

    def test_fixture_attribute_error_is_reported_and_propagated(self):
        self.fixture('first')
        self.fixture('second')
        parser, calls = self.make_parser(outcomes=[
            SchemaEmptyParserError('empty'), AttributeError('parser defect')])
        with self.assertRaisesRegex(AttributeError, 'parser defect'):
            self.run_empty(parser)
        self.assertEqual(len(calls), 2)
        self.assertEqual(runner.glo_values.parserTotal, 2)
        self.assertEqual(runner.glo_values.parserPassed, 1)
        self.assertEqual(runner.glo_values.parserErrored, 1)

    def test_invalid_filename_does_not_replace_generated_test(self):
        self.empty.mkdir()
        (self.empty / 'invalid.txt').write_text('')
        parser, calls = self.make_parser()
        self.assertEqual(str(self.run_empty(parser).result), 'failed')
        self.assertEqual(calls, [('', '', {})])
        self.assertEqual(runner.glo_values.parserTotal, 1)

    def test_invalid_filename_is_checked_after_valid_fixture(self):
        self.fixture('valid')
        (self.empty / 'invalid.txt').write_text('')
        parser, calls = self.make_parser()
        self.assertEqual(str(self.run_empty(parser).result), 'failed')
        self.assertEqual(len(calls), 1)


if __name__ == '__main__':
    unittest.main()
