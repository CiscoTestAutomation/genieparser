"""IOS XE parser for ``show flowcontrol interface``."""

import re

from genie.metaparser import MetaParser
from genie.metaparser.util.schemaengine import Any, Optional


class ShowFlowcontrolInterfaceSchema(MetaParser):
    """Schema for show flowcontrol interface <interface>."""

    schema = {
        'interfaces': {
            Any(): {
                'send_flowcontrol': {
                    Optional('state'): str,
                    Optional('admin'): str,
                    Optional('oper'): str,
                },
                'receive_flowcontrol': {
                    Optional('state'): str,
                    Optional('admin'): str,
                    Optional('oper'): str,
                },
                'rx_pause': int,
                'tx_pause': int,
            },
        },
    }


class ShowFlowcontrolInterface(ShowFlowcontrolInterfaceSchema):
    """Parse the admin/oper flow-control state and pause counters."""

    cli_command = 'show flowcontrol interface {interface}'

    def cli(self, interface, output=None):
        if output is None:
            output = self.device.execute(
                self.cli_command.format(interface=interface))

        # Current IOS XE output pattern
        # Port          Send FlowControl  Receive FlowControl  RxPause TxPause
        #               admin    oper     admin    oper
        # Gi1/0/1       Unsupp.  Unsupp.  on       on          920384 0
        admin_oper_row = re.compile(
            r'^(?P<interface>\S+)\s+'
            r'(?P<send_admin>\S+)\s+(?P<send_oper>\S+)\s+'
            r'(?P<receive_admin>\S+)\s+(?P<receive_oper>\S+)\s+'
            r'(?P<rx_pause>\d+)\s+(?P<tx_pause>\d+)$')

        # Older IOS XE output pattern
        # Port          Send FlowControl  Receive FlowControl  RxPause TxPause
        # Gi1/0/1       on                on                  920384 0
        legacy_row = re.compile(
            r'^(?P<interface>\S+)\s+(?P<send_state>\S+)\s+'
            r'(?P<receive_state>\S+)\s+'
            r'(?P<rx_pause>\d+)\s+(?P<tx_pause>\d+)$')

        parsed = {}
        for line in output.splitlines():
            line = line.strip()
            # Gi1/0/1       Unsupp.  Unsupp.  on       on          920384 0
            match = admin_oper_row.match(line)
            if match:
                fields = match.groupdict()
                # Keep the requested interface name because IOS XE can
                # abbreviate it in the output row.
                parsed.setdefault('interfaces', {})[interface] = {
                    'send_flowcontrol': {
                        'admin': fields['send_admin'],
                        'oper': fields['send_oper'],
                    },
                    'receive_flowcontrol': {
                        'admin': fields['receive_admin'],
                        'oper': fields['receive_oper'],
                    },
                    'rx_pause': int(fields['rx_pause']),
                    'tx_pause': int(fields['tx_pause']),
                }
                continue

            # Gi1/0/1       on                on                  920384 0
            match = legacy_row.match(line)
            if match:
                fields = match.groupdict()
                parsed.setdefault('interfaces', {})[interface] = {
                    'send_flowcontrol': {'state': fields['send_state']},
                    'receive_flowcontrol': {'state': fields['receive_state']},
                    'rx_pause': int(fields['rx_pause']),
                    'tx_pause': int(fields['tx_pause']),
                }

        return parsed
