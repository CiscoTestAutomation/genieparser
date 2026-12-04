''' show_vrrp.py

NXOS parsers for show commands:
    * 'show vrrp summary'
'''

# Python
import re

# Metaparser
from genie.metaparser import MetaParser


class ShowVrrpSummarySchema(MetaParser):
    '''Schema for show vrrp summary.'''

    schema = {
        'total_groups_configured': int,
        'group_state': {
            'init': int,
            'backup': int,
            'master': int,
        },
        'total_enabled_interfaces': int,
        'total_mts': {
            'rx': int,
            'tx': int,
        },
        'total_packets': {
            'rx': int,
            'tx': int,
        },
    }


class ShowVrrpSummary(ShowVrrpSummarySchema):
    '''Parser for show vrrp summary.'''

    cli_command = 'show vrrp summary'

    def cli(self, output=None):
        if output is None:
            output = self.device.execute(self.cli_command)

        ret_dict = {}

        # VRRP Summary
        p1 = re.compile(r'^VRRP +Summary$')

        # Total Number of Groups Configured: 0
        p2 = re.compile(
            r'^Total +Number +of +Groups +Configured: '
            r'+(?P<total_groups_configured>\d+)$'
        )

        # Init : 0        Backup : 0      Master : 0
        p3 = re.compile(
            r'^Init +: +(?P<init>\d+) +Backup +: +(?P<backup>\d+) '
            r'+Master +: +(?P<master>\d+)$'
        )

        # Number of VRRP enabled interfaces : 0
        p4 = re.compile(
            r'^Number +of +VRRP +enabled +interfaces +: '
            r'+(?P<total_enabled_interfaces>\d+)$'
        )

        # Total MTS: Rx: 15, Tx: 1
        p5 = re.compile(
            r'^Total +MTS: +Rx: +(?P<rx>\d+), +Tx: +(?P<tx>\d+)$'
        )

        # Total Pkts: Rx: 0, Tx: 0
        p6 = re.compile(
            r'^Total +Pkts: +Rx: +(?P<rx>\d+), +Tx: +(?P<tx>\d+)$'
        )

        for line in output.splitlines():
            line = line.strip()
            if not line:
                continue

            # VRRP Summary
            m = p1.match(line)
            if m:
                continue

            # Total Number of Groups Configured: 0
            m = p2.match(line)
            if m:
                groups = m.groupdict()
                ret_dict['total_groups_configured'] = int(
                    groups['total_groups_configured']
                )
                continue

            # Init : 0        Backup : 0      Master : 0
            m = p3.match(line)
            if m:
                groups = m.groupdict()
                ret_dict['group_state'] = {
                    'init': int(groups['init']),
                    'backup': int(groups['backup']),
                    'master': int(groups['master']),
                }
                continue

            # Number of VRRP enabled interfaces : 0
            m = p4.match(line)
            if m:
                groups = m.groupdict()
                ret_dict['total_enabled_interfaces'] = int(
                    groups['total_enabled_interfaces']
                )
                continue

            # Total MTS: Rx: 15, Tx: 1
            m = p5.match(line)
            if m:
                groups = m.groupdict()
                ret_dict['total_mts'] = {
                    'rx': int(groups['rx']),
                    'tx': int(groups['tx']),
                }
                continue

            # Total Pkts: Rx: 0, Tx: 0
            m = p6.match(line)
            if m:
                groups = m.groupdict()
                ret_dict['total_packets'] = {
                    'rx': int(groups['rx']),
                    'tx': int(groups['tx']),
                }
                continue

        return ret_dict
