import subprocess
import sys
import textwrap
import unittest
from unittest.mock import Mock, patch

from genie.abstract.package import DEFAULT_ABSTRACT_ORDER
from genie.libs.parser.utils import common


class TestRegexConstrainedArguments(unittest.TestCase):

    def assert_matches(self, search, command, expected):
        for fuzzy in (False, True):
            with self.subTest(search=search, command=command, fuzzy=fuzzy):
                result = common._matches_fuzzy(
                    0, 0, search.split(), command, {}, fuzzy)
                if expected is None:
                    self.assertIsNone(result)
                else:
                    self.assertIsNotNone(result)
                    self.assertEqual(result[0], expected)

    def test_numeric_constraint_requires_full_match(self):
        command = r'show vlan {vlan_id:\d+}'
        self.assert_matches('sh vl 123', command, {'vlan_id': '123'})
        for value in ('abc', '123abc', 'abc123', '-123'):
            self.assert_matches('show vlan ' + value, command, None)

    def test_unconstrained_arguments_keep_existing_values(self):
        self.assert_matches('show vlan abc', 'show vlan {vlan_id}',
                            {'vlan_id': 'abc'})
        self.assert_matches('show label hello world', 'show label {label}',
                            {'label': 'hello world'})

    def test_constrained_and_unconstrained_arguments(self):
        self.assert_matches('show vlan 123 blue',
                            r'show vlan {vlan_id:\d+} {name}',
                            {'vlan_id': '123', 'name': 'blue'})
        self.assert_matches('show vlan bad blue',
                            r'show vlan {vlan_id:\d+} {name}', None)

    def test_constraint_can_accept_second_candidate_span(self):
        self.assert_matches('show label hello world detail',
                            r'show label {label:[a-z]+\s+[a-z]+} detail',
                            {'label': 'hello world'})

    def test_single_token_argument_limits_are_preserved(self):
        self.assert_matches('show vrf blue detail',
                            r'show vrf {vrf:.+} detail', {'vrf': 'blue'})
        self.assert_matches('show vrf blue red detail',
                            r'show vrf {vrf:.+} detail', None)

    def test_quantifiers_do_not_end_argument_specifications(self):
        command = r'show {vlan_id:\d{1,4}} {state:(?:up|down)}'
        self.assert_matches('show 1234 up', command,
                            {'vlan_id': '1234', 'state': 'up'})
        self.assert_matches('show 12345 up', command, None)
        self.assert_matches('show 123 unknown', command, None)

    def test_closing_brace_in_character_class(self):
        self.assert_matches('show blue', r'show {value:[^}]+}',
                            {'value': 'blue'})

    def test_character_class_with_literal_closing_bracket(self):
        for value in (']', '}'):
            with self.subTest(value=value):
                result = common._matches_fuzzy(
                    0, 0, ['show', value], r'show {value:[]}]}', {}, False)
                self.assertIsNotNone(result)
                self.assertEqual(result[0], {'value': value})
        self.assert_matches('show blue', r'show {value:[]}]}', None)

    def test_escaped_braces_in_constraint(self):
        result = common._matches_fuzzy(
            0, 0, ['show', '{blue}'], r'show {value:\{[a-z]+\}}', {}, False)
        self.assertIsNotNone(result)
        self.assertEqual(result[0], {'value': '{blue}'})

    def test_colons_in_constraint_are_preserved(self):
        self.assert_matches('show 12:30', r'show {time:\d{2}:\d{2}}',
                            {'time': '12:30'})
        self.assert_matches('show 12:300', r'show {time:\d{2}:\d{2}}', None)

    def test_embedded_constraint_validates_captured_value(self):
        command = r'get /interface/{interface:\d{1,4}}/detail'
        self.assert_matches('get /interface/123/detail', command,
                            {'interface': '123'})
        for value in ('abc', '123abc', '12345'):
            self.assert_matches('get /interface/' + value + '/detail',
                                command, None)

    def test_embedded_literals_must_match(self):
        command = r'get /interface/{interface:\d+}/detail'
        self.assert_matches('get /other/123/detail', command, None)
        self.assert_matches('get /interface/123/other', command, None)

    def test_suffix_only_embedded_argument(self):
        self.assert_matches('show 123-end', r'show {id:\d+}-end', {'id': '123'})
        self.assert_matches('show abc-end', r'show {id:\d+}-end', None)
        self.assert_matches('show 123-other', r'show {id:\d+}-end', None)

    def test_embedded_literals_are_not_regex(self):
        command = r'get /api.v1/get({id:\d+})'
        result = common._matches_fuzzy(
            0, 0, ['get', '/api.v1/get(123)'], command, {}, False)
        self.assertEqual(result[0], {'id': '123'})
        self.assertIsNone(common._matches_fuzzy(
            0, 0, ['get', '/apiXv1/get(123)'], command, {}, False))

    def test_unconstrained_embedded_argument(self):
        self.assert_matches('get /interface/blue/detail',
                            'get /interface/{interface}/detail',
                            {'interface': 'blue'})

    def test_trailing_quote_preserves_argument_spanning_and_score(self):
        for fuzzy in (False, True):
            for command in ('show {name}"', r'show {name:[a-z]+\s+[a-z]+}"'):
                with self.subTest(command=command, fuzzy=fuzzy):
                    result = common._matches_fuzzy(
                        0, 0, 'show hello world"'.split(), command, {}, fuzzy)
                    self.assertEqual(result, ({'name': 'hello world'}, 210))

    def test_search_regex_quantifier_is_not_an_argument_specification(self):
        self.assertIsNotNone(common._matches_fuzzy(
            0, 0, 'sh a{1,3}'.split(), 'show aa', {}, True))

    def test_invalid_constraints_warn_and_remain_reachable(self):
        for pattern in ('[', '(', r'\d{3,1}', '\\', r'(?P<x>a)(?P<x>b)'):
            for fuzzy in (False, True):
                for prefix, suffix in (('', ''), ('/interface/', '/detail')):
                    command = 'show ' + prefix + '{id:' + pattern + '}' + suffix
                    search = 'show ' + prefix + 'blue' + suffix
                    with self.subTest(pattern=pattern, fuzzy=fuzzy,
                                      command=command):
                        with self.assertLogs(
                                common.log, level='WARNING') as logs:
                            result = common._matches_fuzzy(
                                0, 0, search.split(), command, {}, fuzzy)
                        self.assertIsNotNone(result)
                        self.assertEqual(result[0], {'id': 'blue'})
                        self.assertIn('Invalid regex pattern', logs.output[0])

    def test_valid_constraint_does_not_warn(self):
        with self.assertNoLogs(common.log, level='WARNING'):
            self.assert_matches('show 123', r'show {id:\d+}', {'id': '123'})

    def test_timeout_rejects_standalone_and_embedded_values(self):
        for fuzzy in (False, True):
            for prefix in ('', '/interface/'):
                command = 'show ' + prefix + r'{id:\d+}'
                search = 'show ' + prefix + '123'
                with self.subTest(fuzzy=fuzzy, prefix=prefix):
                    with patch.object(common.regex, 'fullmatch',
                                      side_effect=TimeoutError), \
                            self.assertLogs(
                                common.log, level='WARNING') as logs:
                        result = common._matches_fuzzy(
                            0, 0, search.split(), command, {}, fuzzy)
                    self.assertIsNone(result)
                    self.assertIn('timed out', logs.output[0])

    def test_engine_failure_rejects_standalone_and_embedded_values(self):
        for fuzzy in (False, True):
            for prefix in ('', '/interface/'):
                command = 'show ' + prefix + r'{id:\d+}'
                search = 'show ' + prefix + '123'
                with self.subTest(fuzzy=fuzzy, prefix=prefix):
                    with patch.object(
                            common.regex, 'fullmatch',
                            side_effect=common.regex.error('engine failure')), \
                            self.assertLogs(
                                common.log, level='WARNING') as logs:
                        result = common._matches_fuzzy(
                            0, 0, search.split(), command, {}, fuzzy)
                    self.assertIsNone(result)
                    self.assertIn('rejecting argument value', logs.output[0])

    def test_pathological_constraints_do_not_block_parser_discovery(self):
        # Run behind an external guard so a missing execution timeout cannot
        # hang the test suite. Exercise the real matcher, not a mocked timeout.
        probe = textwrap.dedent(r'''
            from genie.libs.parser.utils import common

            for fuzzy in (False, True):
                for prefix in ('', '/interface/'):
                    for pattern, size in (('(a+)+$', 30), ('(a|aa)+$', 1000)):
                        value = 'a' * size + 'b'
                        constrained = 'show ' + prefix + '{id:' + pattern + '}'
                        fallback = 'show ' + prefix + '{fallback}'
                        common.parser_data = {constrained: {}, fallback: {}}
                        result = common._fuzzy_search_command(
                            'show ' + prefix + value, fuzzy)
                        assert result == [
                            (fallback, None, {'fallback': value})], result
        ''')
        result = subprocess.run(
            [sys.executable, '-c', probe], capture_output=True, text=True,
            timeout=10)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('timed out', result.stderr)

    def test_constraints_preserve_scores(self):
        for fuzzy in (False, True):
            for search, plain, constrained in (
                    ('show 123', 'show {id}', r'show {id:\d+}'),
                    ('get /123', 'get /{id}', r'get /{id:\d+}')):
                with self.subTest(search=search, fuzzy=fuzzy):
                    self.assertEqual(
                        common._matches_fuzzy(0, 0, search.split(), plain,
                                              {}, fuzzy),
                        common._matches_fuzzy(0, 0, search.split(), constrained,
                                              {}, fuzzy))

    def test_fuzzy_regex_after_constrained_argument(self):
        for search, command in (
                ('show 123 .* detail',
                 r'show {id:\d{1,4}} interface detail'),
                ('get /123 .* detail',
                 r'get /{id:\d{1,4}} interface detail')):
            with self.subTest(command=command):
                result = common._matches_fuzzy(
                    0, 0, search.split(), command, {}, True)
                self.assertIsNotNone(result)
                self.assertEqual(result[0], {'id': '123'})

    def test_fuzzy_regex_before_constrained_argument(self):
        result = common._matches_fuzzy(
            0, 0, 'show .* 123'.split(),
            r'show interface {id:\d{1,4}}', {}, True)
        self.assertIsNotNone(result)
        self.assertEqual(result[0], {'id': '123'})
        self.assertIsNone(common._matches_fuzzy(
            0, 0, 'show .* abc'.split(),
            r'show interface {id:\d{1,4}}', {}, True))

    def test_fuzzy_regex_cannot_skip_required_argument(self):
        self.assertIsNone(common._matches_fuzzy(
            0, 0, 'show .*'.split(), r'show interface {id:\d+}', {}, True))


class TestConstrainedArgumentLookup(unittest.TestCase):

    def test_lookup_filters_commands_by_constraint(self):
        numeric = r'show value {id:\d{1,4}}'
        alphabetic = r'show value {name:[a-z]+}'
        with patch.object(common, 'parser_data', {numeric: {}, alphabetic: {}}):
            for fuzzy in (False, True):
                with self.subTest(fuzzy=fuzzy):
                    self.assertEqual(
                        common._fuzzy_search_command('sh val 123', fuzzy),
                        [(numeric, None, {'id': '123'})])
                    self.assertEqual(
                        common._fuzzy_search_command('sh val blue', fuzzy),
                        [(alphabetic, None, {'name': 'blue'})])
                    self.assertEqual(
                        common._fuzzy_search_command('sh val 123blue', fuzzy),
                        [])

    def test_overlapping_quantifiers_resolve_existing_ambiguity(self):
        first = r'show {id:\d{1,4}}'
        second = r'show {number:\d+}'
        with patch.object(common, 'parser_data', {first: {}, second: {}}):
            self.assertEqual(common._fuzzy_search_command('show 123', False),
                             [(first, None, {'id': '123'})])
            self.assertEqual(
                len(common._fuzzy_search_command('show 123', True)), 2)

    def test_get_parser_renders_command_without_regex_metadata(self):
        class CommandRegistry(dict):
            order = DEFAULT_ABSTRACT_ORDER

        class Parser:
            def cli(self, id, command=None, output=None):
                pass

        command = r'get /interface/{id:\d{1,4}}/detail'
        registry = CommandRegistry({command: {}})
        with patch.object(common, 'parser_data', registry), \
                patch.object(common.Lookup, 'tokens_from_device',
                             return_value={'os': 'iosxe'}), \
                patch.object(common, '_get_parser_cls',
                             return_value=Parser) as lookup, \
                patch.object(common, 'INTERNAL', False):
            result = common.get_parser('get /interface/123/detail', Mock())

        self.assertEqual(result, (Parser, {
            'id': '123', 'command': 'get /interface/123/detail'}))
        lookup.assert_called_once_with(command, {'os': 'iosxe'})

    def test_get_parser_renders_unconstrained_command(self):
        class Parser:
            def cli(self, id, command=None, output=None):
                pass

        with patch.object(common, 'parser_data', Mock()), \
                patch.object(common.Lookup, 'tokens_from_device',
                             return_value={}), \
                patch.object(common, '_fuzzy_search_command',
                             return_value=[
                                 ('show {id}', Parser, {'id': 'blue'})]), \
                patch.object(common, 'INTERNAL', False):
            result = common.get_parser('show blue', Mock())
        self.assertEqual(result, (Parser, {
            'id': 'blue', 'command': 'show blue'}))


if __name__ == '__main__':
    unittest.main()
