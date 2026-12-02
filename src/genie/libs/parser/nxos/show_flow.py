''' show_flow.py

NXOS parsers for the following show commands:
    * show flow rtp errors active ipv4
'''

# Python
import re

# Metaparser
from genie.metaparser import MetaParser
from genie.metaparser.util.schemaengine import Any, Optional

# Parser utils
from genie.libs.parser.utils.common import Common


# ==============================================
# Schema for:
#   * 'show flow rtp errors active ipv4'
# ==============================================
class ShowFlowRtpErrorsActiveIpv4Schema(MetaParser):
    '''Schema for:
        * 'show flow rtp errors active ipv4'
    '''

    schema = {
        Optional('rtp_flow_timeout_minutes'): int,
        Optional('address_family'): str,
        Optional('ipv4_entries'): {
            Any(): {
                'source_ip': str,
                'destination_ip': str,
                'bridge_domain_id': int,
                'source_port': int,
                'destination_port': int,
                'interface': str,
                'vrf': str,
                'packet_count': int,
                'bits_per_sec': int,
                'flow_start': str,
                'packet_loss': int,
                'loss_start': str,
                'loss_end': str,
            },
        },
    }


# ==============================================
# Parser for:
#   * 'show flow rtp errors active ipv4'
# ==============================================
class ShowFlowRtpErrorsActiveIpv4(ShowFlowRtpErrorsActiveIpv4Schema):
    '''Parser for:
        * 'show flow rtp errors active ipv4'
    '''

    cli_command = 'show flow rtp errors active ipv4'

    def cli(self, output=None, **kwargs):
        if output is None:
            output = self.device.execute(self.cli_command)

        ret_dict = {}
        entry_index = 0

        # RTP Flow timeout is 1 minutes
        p1 = re.compile(r'^RTP +Flow +timeout +is +(?P<timeout>\d+) +minutes$')

        # IPV4 Entries
        p2 = re.compile(r'^(?P<address_family>IPV4) +Entries$')

        # SIP             DIP             BD ID   S-Port  D-Port  Intf/Vlan Name      Vrf     Packet Count     BitsPerSec   FlowStart                 Packet Loss Loss Start                Loss End
        p3 = re.compile(r'^SIP +DIP +BD +ID +S-Port +D-Port +Intf/Vlan +Name +Vrf +Packet +Count +BitsPerSec +FlowStart +Packet +Loss +Loss +Start +Loss +End$')

        # 46.1.0.200      239.1.2.3       4104    18004   18016   Ethernet1/5         default 12               3200         06:48:24 UTC Aug 19 2025  720885      06:48:25 UTC Aug 19 2025  N/A
        p4 = re.compile(r'^(?P<source_ip>\d{1,3}(?:\.\d{1,3}){3}) +(?P<destination_ip>\d{1,3}(?:\.\d{1,3}){3}) +(?P<bridge_domain_id>\d+) +(?P<source_port>\d+) +(?P<destination_port>\d+) +(?P<interface>\S+) +(?P<vrf>\S+) +(?P<packet_count>\d+) +(?P<bits_per_sec>\d+) +(?P<flow_start>(?:N/A|\d{2}:\d{2}:\d{2} +\S+ +\S+ +\d{2} +\d{4})) +(?P<packet_loss>\d+) +(?P<loss_start>(?:N/A|\d{2}:\d{2}:\d{2} +\S+ +\S+ +\d{2} +\d{4})) +(?P<loss_end>N/A|\d{2}:\d{2}:\d{2} +\S+ +\S+ +\d{2} +\d{4})$')

        for line in output.splitlines():
            line = line.strip()

            if not line:
                continue

            # RTP Flow timeout is 1 minutes
            m = p1.match(line)
            if m:
                ret_dict['rtp_flow_timeout_minutes'] = int(m.groupdict()['timeout'])
                continue

            # IPV4 Entries
            m = p2.match(line)
            if m:
                ret_dict['address_family'] = m.groupdict()['address_family'].lower()
                continue

            # SIP             DIP             BD ID   S-Port  D-Port  Intf/Vlan Name      Vrf     Packet Count     BitsPerSec   FlowStart                 Packet Loss Loss Start                Loss End
            m = p3.match(line)
            if m:
                continue

            # 46.1.0.200      239.1.2.3       4104    18004   18016   Ethernet1/5         default 12               3200         06:48:24 UTC Aug 19 2025  720885      06:48:25 UTC Aug 19 2025  N/A
            m = p4.match(line)
            if m:
                group = m.groupdict()
                entries_dict = ret_dict.setdefault('ipv4_entries', {})
                entry_dict = entries_dict.setdefault(entry_index, {})
                entry_dict.update({
                    'source_ip': group['source_ip'],
                    'destination_ip': group['destination_ip'],
                    'bridge_domain_id': int(group['bridge_domain_id']),
                    'source_port': int(group['source_port']),
                    'destination_port': int(group['destination_port']),
                    'interface': Common.convert_intf_name(group['interface']),
                    'vrf': group['vrf'],
                    'packet_count': int(group['packet_count']),
                    'bits_per_sec': int(group['bits_per_sec']),
                    'flow_start': group['flow_start'],
                    'packet_loss': int(group['packet_loss']),
                    'loss_start': group['loss_start'],
                    'loss_end': group['loss_end'],
                })
                entry_index += 1
                continue

        return ret_dict
