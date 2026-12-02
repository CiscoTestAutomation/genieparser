"""IOS-XE parsers for QFP ALG memory and AIC diagnostics.

Implemented commands:
    show platform hardware qfp active feature alg memory
    show platform hardware qfp active feature aic {protocol} engine status
    show platform hardware qfp active feature aic {protocol} engine all
    show platform hardware qfp active feature aic {protocol} policy all
    show platform hardware qfp active feature aic {protocol} policy last
    show platform hardware qfp active feature aic smtp sig-table current
"""

import re

from genie.metaparser import MetaParser
from genie.metaparser.util.schemaengine import Any, ListOf, Optional


class ShowPlatformHardwareQfpActiveFeatureAlgMemorySchema(MetaParser):
    """Schema for show platform hardware qfp active feature alg memory."""

    schema = {
        'pools': {
            Any(): {
                'num_entries': int,
                'entry_limit': int,
                'size_bytes': int,
                'num_additions': int,
            }
        },
        Optional('tables'): {
            Any(): {
                'num_entries': int,
                'size_bytes': int,
            }
        },
    }


class ShowPlatformHardwareQfpActiveFeatureAlgMemory(
        ShowPlatformHardwareQfpActiveFeatureAlgMemorySchema):
    """Parser for show platform hardware qfp active feature alg memory."""

    cli_command = 'show platform hardware qfp active feature alg memory'

    def cli(self, command, output=None):
        if output is None:
            output = self.device.execute(command)

        if not output.strip():
            return {}

        parsed = {'pools': {}}
        # SIP_POOL             1   4096   2097152   0
        p1 = re.compile(
            r'^(?P<name>.+?)\s+(?P<num_entries>\d+)\s+'
            r'(?P<entry_limit>\d+)\s+(?P<size_bytes>\d+)\s+'
            r'(?P<num_additions>\d+)$')
        # sip_table: Num-Entries: 1, Size(bytes): 1024
        p2 = re.compile(
            r'^(?P<name>.+?):\s+Num-Entries:\s*(?P<num_entries>\d+),\s*'
            r'Size\(bytes\):\s*(?P<size_bytes>\d+)$')
        for line in output.splitlines():
            line = line.strip()
            # SIP_POOL             1   4096   2097152   0
            match = p1.match(line)
            if match:
                values = match.groupdict()
                name = values.pop('name').strip()
                parsed['pools'][name] = {
                    key: int(value) for key, value in values.items()}
                continue
            # sip_table: Num-Entries: 1, Size(bytes): 1024
            match = p2.match(line)
            if match:
                values = match.groupdict()
                name = values.pop('name').strip()
                parsed.setdefault('tables', {})[name] = {
                    key: int(value) for key, value in values.items()}
                continue
        return parsed


class ShowPlatformHardwareQfpActiveFeatureAicEngineStatusSchema(MetaParser):
    """Schema for the AIC protocol engine status command."""

    schema = {
        'protocol': str,
        Optional('engine_version'): int,
        Optional('number_of_default_signatures'): int,
        Optional('number_of_user_signatures'): int,
        Optional('number_of_regex_tables'): int,
        Optional('number_of_states'): int,
        Optional('engine_size'): int,
    }


class ShowPlatformHardwareQfpActiveFeatureAicEngineStatus(
        ShowPlatformHardwareQfpActiveFeatureAicEngineStatusSchema):
    """Parser for the AIC protocol engine status command."""

    cli_command = (
        'show platform hardware qfp active feature aic {protocol} '
        'engine status')

    def cli(self, protocol, output=None):
        if output is None:
            command = self.cli_command.format(protocol=protocol)
            output = self.device.execute(command)

        if not output.strip():
            return {}

        parsed = {'protocol': protocol.lower()}
        # AIC imap engine status
        p1 = re.compile(r'^AIC (?P<protocol>\w+) engine status$')
        # Engine version: 1
        p2 = re.compile(r'^Engine version: (?P<value>\d+)$')
        # Number of default sigs: 32
        p3 = re.compile(r'^Number of default sigs: (?P<value>\d+)$')
        # Number of user sigs: 12
        p4 = re.compile(r'^Number of user sigs: (?P<value>\d+)$')
        # Number of reg tables: 6
        p5 = re.compile(r'^Number of reg tables: (?P<value>\d+)$')
        # Number of states: 264
        p6 = re.compile(r'^Number of states: (?P<value>\d+)$')
        # Imap engine size: 140448
        p7 = re.compile(r'^\w+ engine size: (?P<value>\d+)$')
        patterns = (
            (p2, 'engine_version'),
            (p3, 'number_of_default_signatures'),
            (p4, 'number_of_user_signatures'),
            (p5, 'number_of_regex_tables'),
            (p6, 'number_of_states'),
            (p7, 'engine_size'),
        )
        for line in output.splitlines():
            line = line.strip()
            # AIC imap engine status
            match = p1.match(line)
            if match:
                parsed['protocol'] = match.groupdict()['protocol'].lower()
                continue
            for pattern, key in patterns:
                # Engine status output field, for example: Number of states: 264
                match = pattern.match(line)
                if match:
                    parsed[key] = int(match.groupdict()['value'])
                    continue
        return parsed


class ShowPlatformHardwareQfpActiveFeatureAicEngineAllSchema(MetaParser):
    """Schema for the AIC protocol engine all command."""

    schema = {
        'protocol': str,
        Optional('number_of_engines_downloaded'): int,
        Optional('number_of_regex_tables_downloaded'): int,
        Optional('total_engine_size'): int,
        Optional('signature_tables'): ListOf({
            'version': int,
            'dirty': bool,
            'regex_tables_downloaded': int,
        }),
    }


class ShowPlatformHardwareQfpActiveFeatureAicEngineAll(
        ShowPlatformHardwareQfpActiveFeatureAicEngineAllSchema):
    """Parser for the AIC protocol engine all command."""

    cli_command = (
        'show platform hardware qfp active feature aic {protocol} '
        'engine all')

    def cli(self, protocol, output=None):
        if output is None:
            command = self.cli_command.format(protocol=protocol)
            output = self.device.execute(command)

        if not output.strip():
            return {}

        parsed = {'protocol': protocol.lower()}
        signature_rows = []
        # AIC imap sig table summary
        p1 = re.compile(r'^AIC (?P<protocol>\w+) sig table summary$')
        # Number of engines downloaded: 1
        p2 = re.compile(r'^Number of engines downloaded: (?P<value>\d+)$')
        # Number of regex tables downloaded: 6
        p3 = re.compile(r'^Number of regex tables downloaded: (?P<value>\d+)$')
        # Total size of engine regex tables : 140448
        p4 = re.compile(r'^Total size of engine regex tables\s*:\s*(?P<value>\d+)$')
        # 1 true 6
        p5 = re.compile(
            r'^(?P<version>\d+)\s+(?P<dirty>true|false)\s+(?P<count>\d+)$', re.I)
        for line in output.splitlines():
            line = line.strip()
            # AIC imap sig table summary
            match = p1.match(line)
            if match:
                parsed['protocol'] = match.groupdict()['protocol'].lower()
                continue
            # Number of engines downloaded: 1
            match = p2.match(line)
            if match:
                parsed['number_of_engines_downloaded'] = int(
                    match.groupdict()['value'])
                continue
            # Number of regex tables downloaded: 6
            match = p3.match(line)
            if match:
                parsed['number_of_regex_tables_downloaded'] = int(
                    match.groupdict()['value'])
                continue
            # Total size of engine regex tables : 140448
            match = p4.match(line)
            if match:
                parsed['total_engine_size'] = int(match.groupdict()['value'])
                continue
            # 1 true 6
            match = p5.match(line)
            if match:
                values = match.groupdict()
                signature_rows.append({
                    'version': int(values['version']),
                    'dirty': values['dirty'].lower() == 'true',
                    'regex_tables_downloaded': int(values['count']),
                })
                continue
        if signature_rows:
            parsed['signature_tables'] = signature_rows
        return parsed


class ShowPlatformHardwareQfpActiveFeatureAicPolicyAllSchema(MetaParser):
    """Schema for the AIC protocol policy all command."""

    schema = {
        'protocol': str,
        'number_of_downloaded_policies': int,
        'number_of_active_policies': int,
        'number_of_dirty_policies': int,
        Optional('policies'): ListOf({
            'cg_id': int,
            'label': str,
            'dirty': bool,
        }),
    }


class ShowPlatformHardwareQfpActiveFeatureAicPolicyAll(
        ShowPlatformHardwareQfpActiveFeatureAicPolicyAllSchema):
    """Parser for the AIC protocol policy all command."""

    cli_command = (
        'show platform hardware qfp active feature aic {protocol} '
        'policy all')

    def cli(self, protocol, output=None):
        if output is None:
            command = self.cli_command.format(protocol=protocol)
            output = self.device.execute(command)

        if not output.strip():
            return {}

        parsed = {'protocol': protocol.lower(), 'policies': []}
        # AIC imap policy summary
        p1 = re.compile(r'^AIC (?P<protocol>\w+) policy summary$')
        # Number of downloaded policies: 1
        p2 = re.compile(r'^Number of downloaded policies: (?P<value>\d+)$')
        # Number of active policies: 1
        p3 = re.compile(r'^Number of active policies: (?P<value>\d+)$')
        # Number of dirty policies: 0
        p4 = re.compile(r'^Number of dirty policies: (?P<value>\d+)$')
        # 4237968       23            false
        p5 = re.compile(
            r'^(?P<cg_id>\d+)\s+(?P<label>\S+)\s+(?P<dirty>true|false)$', re.I)
        for line in output.splitlines():
            line = line.strip()
            # AIC imap policy summary
            match = p1.match(line)
            if match:
                parsed['protocol'] = match.groupdict()['protocol'].lower()
                continue
            # Number of downloaded policies: 1
            match = p2.match(line)
            if match:
                parsed['number_of_downloaded_policies'] = int(
                    match.groupdict()['value'])
                continue
            # Number of active policies: 1
            match = p3.match(line)
            if match:
                parsed['number_of_active_policies'] = int(
                    match.groupdict()['value'])
                continue
            # Number of dirty policies: 0
            match = p4.match(line)
            if match:
                parsed['number_of_dirty_policies'] = int(
                    match.groupdict()['value'])
                continue
            # 4237968       23            false
            match = p5.match(line)
            if match:
                values = match.groupdict()
                parsed['policies'].append({
                    'cg_id': int(values['cg_id']),
                    'label': values['label'],
                    'dirty': values['dirty'].lower() == 'true',
                })
                continue
        if not parsed['policies']:
            parsed.pop('policies')
        return parsed


class ShowPlatformHardwareQfpActiveFeatureAicPolicyLastSchema(MetaParser):
    """Schema for the AIC protocol policy last command."""

    schema = {
        'protocol': str,
        'cg_id': int,
        'label': str,
        'pid': int,
        Optional('engine_version'): int,
        'dirty': bool,
        'number_of_classes': int,
        Optional('classes'): ListOf({
            'class_id': int,
            'actions': int,
        }),
    }


class ShowPlatformHardwareQfpActiveFeatureAicPolicyLast(
        ShowPlatformHardwareQfpActiveFeatureAicPolicyLastSchema):
    """Parser for the AIC protocol policy last command."""

    cli_command = (
        'show platform hardware qfp active feature aic {protocol} '
        'policy last')

    def cli(self, protocol, output=None):
        if output is None:
            command = self.cli_command.format(protocol=protocol)
            output = self.device.execute(command)

        if not output.strip():
            return {}

        parsed = {'protocol': protocol.lower(), 'classes': []}
        # AIC imap policy detail
        p1 = re.compile(r'^AIC (?P<protocol>\w+) policy detail$')
        # Cg id: 4237968
        p2 = re.compile(r'^Cg id: (?P<value>\d+)$', re.I)
        # Label: 23
        p3 = re.compile(r'^Label: (?P<value>\S+)$')
        # Pid: 4237968
        p4 = re.compile(r'^Pid: (?P<value>\d+)$')
        # Engine version: 1
        p5 = re.compile(r'^Engine version: (?P<value>\d+)$')
        # Dirty flag: false
        p6 = re.compile(r'^Dirty flag: (?P<value>true|false)$', re.I)
        # Number of classes: 2
        p7 = re.compile(r'^Number of classes: (?P<value>\d+)$')
        # 14352465      20
        p8 = re.compile(r'^(?P<class_id>\d+)\s+(?P<actions>\d+)$')
        for line in output.splitlines():
            line = line.strip()
            # AIC imap policy detail
            match = p1.match(line)
            if match:
                parsed['protocol'] = match.groupdict()['protocol'].lower()
                continue
            # Cg id: 4237968
            match = p2.match(line)
            if match:
                parsed['cg_id'] = int(match.groupdict()['value'])
                continue
            # Label: 23
            match = p3.match(line)
            if match:
                parsed['label'] = match.groupdict()['value']
                continue
            # Pid: 4237968
            match = p4.match(line)
            if match:
                parsed['pid'] = int(match.groupdict()['value'])
                continue
            # Engine version: 1
            match = p5.match(line)
            if match:
                parsed['engine_version'] = int(match.groupdict()['value'])
                continue
            # Dirty flag: false
            match = p6.match(line)
            if match:
                parsed['dirty'] = match.groupdict()['value'].lower() == 'true'
                continue
            # Number of classes: 2
            match = p7.match(line)
            if match:
                parsed['number_of_classes'] = int(match.groupdict()['value'])
                continue
            # 14352465      20
            match = p8.match(line)
            if match:
                values = match.groupdict()
                parsed['classes'].append({
                    'class_id': int(values['class_id']),
                    'actions': int(values['actions']),
                })
                continue
        if not parsed['classes']:
            parsed.pop('classes')
        return parsed


class ShowPlatformHardwareQfpActiveFeatureAicSmtpSigTableCurrentSchema(
        MetaParser):
    """Schema for the AIC SMTP signature table command."""

    schema = {
        'signatures': {
            Any(): str,
        }
    }


class ShowPlatformHardwareQfpActiveFeatureAicSmtpSigTableCurrent(
        ShowPlatformHardwareQfpActiveFeatureAicSmtpSigTableCurrentSchema):
    """Parser for the AIC SMTP signature table command."""

    cli_command = (
        'show platform hardware qfp active feature aic smtp '
        'sig-table current')

    def cli(self, command, output=None):
        if output is None:
            output = self.device.execute(command)

        if not output.strip():
            return {}

        parsed = {'signatures': {}}
        signature_id = None
        signature_pattern = None
        # Sig id: 1
        p1 = re.compile(r'^Sig id: (?P<signature_id>\d+)$')
        # Sig pattern: AUTH
        p2 = re.compile(r'^Sig pattern: ?(?P<pattern>.*)$')
        for line in output.splitlines():
            # Sig id: 1
            match = p1.match(line)
            if match:
                if signature_id is not None and signature_pattern is not None:
                    parsed['signatures'][signature_id] = signature_pattern
                signature_id = int(match.groupdict()['signature_id'])
                signature_pattern = None
                continue
            # Sig pattern: AUTH
            match = p2.match(line)
            if match and signature_id is not None:
                signature_pattern = match.groupdict()['pattern']
                continue
            if (signature_id is not None and signature_pattern is not None
                    and line):
                signature_pattern += '\n' + line
                continue
        if signature_id is not None and signature_pattern is not None:
            parsed['signatures'][signature_id] = signature_pattern
        return parsed
