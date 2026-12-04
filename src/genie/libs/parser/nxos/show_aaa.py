"""show_aaa.py

NXOS parsers for the following show commands:
    * 'show running-config aaa'
"""

import re

from genie.metaparser import MetaParser
from genie.metaparser.util.schemaengine import Any, ListOf, Optional


# ==========================================
# Schema for 'show running-config aaa'
# ==========================================
class ShowRunningConfigAaaSchema(MetaParser):
    """Schema for show running-config aaa"""

    schema = {
        Optional('version'): str,
        Optional('bios_version'): str,
        'authentication': {
            Optional('login'): {
                Any(): {
                    'methods': ListOf({
                        'method': str,
                        Optional('group'): str,
                    }),
                },
            },
            Optional('rejected'): {
                'attempts': int,
                'time_window': int,
                'ban_time': int,
            },
        },
        Optional('accounting'): {
            Any(): {
                'methods': ListOf({
                    'method': str,
                    Optional('group'): str,
                }),
            },
        },
    }


# ==========================================
# Parser for 'show running-config aaa'
# ==========================================
class ShowRunningConfigAaa(ShowRunningConfigAaaSchema):
    """Parser for show running-config aaa"""

    cli_command = 'show running-config aaa'

    def cli(self, output=None):
        if output is None:
            output = self.device.execute(self.cli_command)

        ret_dict = {}

        # !Command: show running-config aaa
        p1 = re.compile(r'^!Command: +show +running-config +aaa$')

        # !Running configuration last done at: Mon Sep 21 05:47:07 2026
        # !Time: Mon Sep 21 06:43:27 2026
        p2 = re.compile(r'^!(?:Running +configuration +last +done +at|Time): +[A-Za-z]{3} +[A-Za-z]{3} +\d{1,2} +\d{2}:\d{2}:\d{2} +\d{4}$')

        # version 10.7(1) Bios:version 05.54
        p3 = re.compile(
            r'^version +(?P<version>\S+) +Bios:version '
            r'(?P<bios_version>\S+)$'
        )

        # aaa authentication login default group ise_rad_v4
        p4 = re.compile(r'^aaa +authentication +login +(?P<login_type>\S+) +group +(?P<group>\S+)$')

        # aaa authentication login console local
        p5 = re.compile(r'^aaa +authentication +login +(?P<login_type>\S+) +(?P<method>local)$')

        # aaa accounting default group ise_rad_v4
        p6 = re.compile(r'^aaa +accounting +(?P<accounting_type>\S+) +group +(?P<group>\S+)$')

        # aaa authentication rejected 1 in 10 ban 10
        p7 = re.compile(r'^aaa +authentication +rejected +(?P<attempts>\d+) +in +(?P<time_window>\d+) +ban +(?P<ban_time>\d+)$')

        for line in output.splitlines():
            line = line.strip()
            if not line:
                continue

            # !Command: show running-config aaa
            m = p1.match(line)
            if m:
                continue

            # !Running configuration last done at: Mon Sep 21 05:47:07 2026
            # !Time: Mon Sep 21 06:43:27 2026
            m = p2.match(line)
            if m:
                continue

            # version 10.7(1) Bios:version 05.54
            m = p3.match(line)
            if m:
                groups = m.groupdict()
                ret_dict.update({
                    'version': groups['version'],
                    'bios_version': groups['bios_version'],
                })
                continue

            # aaa authentication login default group ise_rad_v4
            m = p4.match(line)
            if m:
                groups = m.groupdict()
                login_dict = ret_dict.setdefault('authentication', {}) \
                    .setdefault('login', {}) \
                    .setdefault(groups['login_type'], {})
                methods_list = login_dict.setdefault('methods', [])
                methods_list.append({
                    'method': 'group',
                    'group': groups['group'],
                })
                continue

            # aaa authentication login console local
            m = p5.match(line)
            if m:
                groups = m.groupdict()
                login_dict = ret_dict.setdefault('authentication', {}) \
                    .setdefault('login', {}) \
                    .setdefault(groups['login_type'], {})
                methods_list = login_dict.setdefault('methods', [])
                methods_list.append({'method': groups['method']})
                continue

            # aaa accounting default group ise_rad_v4
            m = p6.match(line)
            if m:
                groups = m.groupdict()
                accounting_dict = ret_dict.setdefault('accounting', {}) \
                    .setdefault(groups['accounting_type'], {})
                methods_list = accounting_dict.setdefault('methods', [])
                methods_list.append({
                    'method': 'group',
                    'group': groups['group'],
                })
                continue

            # aaa authentication rejected 1 in 10 ban 10
            m = p7.match(line)
            if m:
                groups = m.groupdict()
                authentication_dict = ret_dict.setdefault('authentication', {})
                authentication_dict['rejected'] = {
                    'attempts': int(groups['attempts']),
                    'time_window': int(groups['time_window']),
                    'ban_time': int(groups['ban_time']),
                }
                continue

        return ret_dict
