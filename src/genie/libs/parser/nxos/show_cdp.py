'''  show_cdp.py

NXOS parsers for the following show commands:

    * 'show cdp neighbors'
    * 'show cdp neighbors detail'

'''

# Python
import re

# Metaparser
from genie.libs.parser.utils.common import Common
from genie.metaparser import MetaParser
from genie.metaparser.util.schemaengine import Any, Optional


class ShowCdpNeighborsSchema(MetaParser):

    ''' Schema for:
        * 'show cdp neighbors'
    '''

    schema = {
        'cdp':
            {Optional('index'):
                {Any():
                    {'device_id': str,
                     'local_interface': str,
                     'hold_time': int,
                     Optional('capability'): str,
                     'platform': str,
                     'port_id': str, }, }, },
    }


# ================================
# Parser for 'show cdp neighbors'
# ================================
class ShowCdpNeighbors(ShowCdpNeighborsSchema):

    cli_command = ['show cdp neighbors', 'show cdp neighbors interface {interface}']
    exclude = ['hold_time']

    def cli(self, output=None, interface=None):

        if output is None:
            if interface:
                cmd = self.cli_command[1].format(interface=interface)
            else:
                cmd = self.cli_command[0]
            
            out = self.device.execute(cmd)
        else:
            out = output

        # Capability Codes:
        # R - Router, T - Trans-Bridge, B - Source-Route-Bridge
        # S - Switch, H - Host, I - IGMP, r - Repeater,
        # V - VoIP-Phone, D - Remotely-Managed-Device,
        # s - Supports-STP-Dispute

        # No platform
        # R5.cisco.com Gig 0/0 125 R B Gig 0/0
        # kanntp01-01         Eth1/3         168    H         FAS8020       e0c
        p1 = re.compile(r'^(?P<device_id>\S+) +'
                        r'(?P<local_interface>[a-zA-Z]+[\s]*[\d\/\.]+) +'
                        r'(?P<hold_time>\d+) +(?P<capability>[RTBSHIVDrs\s]+)'
                        r'(?: +(?P<platform>[\w\-]+) )? +'
                        r'(?P<port_id>(vmnic|Eth|Te|Gig|Fas|Lo|Po|Tu|mgmt|cont|e)[a-zA-Z0-9\/\-]+)$')

        # device6 Gig 0 157 R S I C887VA-W- WGi 0
        # switchB                Ethernet2/3     177     R S I    WS-C2960-24TC Ethernet1/4
        # Switch mgmt0 163 S I WS-C2960-24TC Fas0/21
        # swordfish-6k-2 Eth3/2 149 R S I WS-C6506-E Gig1/38
        p2 = re.compile(r'^(?P<device_id>\S+) +'
                        r'(?P<local_interface>[a-zA-Z]+[\s]*[\d\/\.]+) +'
                        r'(?P<hold_time>\d+) +(?P<capability>[RTBSHIVDrs\s]+) +'
                        r'(?P<platform>[\S\s]+) +'
                        r'(?P<port_id>(vmnic|Eth|Te|Gig|Fas|Lo|Po|Tu|mgmt|cont)[a-zA-Z0-9\/\-]+)$')

        # p3 and p4: If Device Id is not on same line as everything else
        # vsm-p(2094532764140613037)
        # Ten-GigabitEthernet2/0/20
        p3 = re.compile(r'^(?P<device_id>\S+)$')

        #   mgmt0 141 R B T S Nexus1000V control0
        p4 = re.compile(r'^(?P<local_interface>[a-zA-Z]+[\s]*[\d\/\.]+) +'
                        r'(?P<hold_time>\d+) +(?P<capability>[RTBSHIVDrs\s]+) +'
                        r'(?P<platform>[\S\s]+) +'
                        r'(?P<port_id>(vmnic|Eth|Te|TwentyFiveGigE|Gig|Fas|Lo|Po|Tu|mgmt|cont)[a-zA-Z0-9\/\-]+)$')

        # p3 and p5: If Port Id is not on same line
        # 1111-2222-3333      Eth1/3         130    S         HPE 2200AF-48
        # Eth1/5         120    S         VMware ESX    vmnic1
        # Eth1/26           163    R S I s       N5K-C5596UP   Eth1/25
        p5 = re.compile(r'^(?P<device_id>\S+) +'
                        r'(?P<local_interface>[a-zA-Z]+[\s]*[\d\/\.]+) +'
                        r'(?P<hold_time>\d+) +(?P<capability>[RTBSHIVDrs\s]+) +'
                        r'(?P<platform>[\S\s]+)$')        

        # p6: For Linux neighbor all in one line
        # shkothap-lnx        Eth1/1/1       119    R S H     Linux         enp2s0
        p6 = re.compile(r'^(?P<device_id>\S+) +'
                        r'(?P<local_interface>[a-zA-Z]+[\s]*[\d\/\.]+) +'
                        r'(?P<hold_time>\d+) +(?P<capability>[RTBSHIVDrs\s]+) +'
                        r'(?P<platform>[Ll]inux[\S\s]*) +'        
                        r'(?P<port_id>[a-z0-9]+)$')

        # p7: For Linux neighbor split in two lines
        #                    Eth1/1/2       119    R S H     Linux         enp2s1
        p7 = re.compile(r'^(?P<local_interface>[a-zA-Z]+[\s]*[\d\/\.]+) +'
                        r'(?P<hold_time>\d+) +(?P<capability>[RTBSHIVDrs\s]+) +'
                        r'(?P<platform>[Ll]inux[\S\s]*) +'        
                        r'(?P<port_id>[a-z0-9]+)$')

        device_id_index = 0

        parsed_dict = {}

        # NX-OS may wrap a long remote port onto a third line after
        # the device ID and local interface. Only join a valid p4 row.
        lines = out.splitlines()
        for index, line in enumerate(lines):
            line = line.strip()

            result = p1.match(line)
            if not result:
                result = p2.match(line)
            if not result:
                result = p6.match(line)
    
            if result:

                device_id_index += 1

                device_dict = parsed_dict.setdefault('cdp', {})\
                    .setdefault('index', {}).setdefault(device_id_index, {})

                group = result.groupdict()

                device_dict['device_id'] = group['device_id'].strip()
                device_dict['local_interface'] = Common\
                    .convert_intf_name(intf=group['local_interface'].strip())
                device_dict['hold_time'] = int(group['hold_time'])
                device_dict['capability'] = group['capability'].strip()
                if group['platform']:
                    device_dict['platform'] = group['platform'].strip()
                elif not group['platform']:
                    device_dict['platform'] = ''

                device_dict['port_id'] = Common\
                    .convert_intf_name(intf=group['port_id'].strip())

                continue

            result = p3.match(line)
            if result and index and device_id_index and 'local_interface' not in device_dict:
                wrapped = p4.match(lines[index - 1].strip() + ' ' + line)
                if wrapped:
                    line = wrapped.group()
                    result = None
            if result:
                group = result.groupdict()
                if 'Eth' not in group['device_id']:
                    device_id_index += 1
                    device_dict = parsed_dict.setdefault('cdp', {})\
                        .setdefault('index', {}).setdefault(device_id_index, {})
                    device_dict['device_id'] = group['device_id'].strip()
                else:
                    device_dict['port_id'] = Common\
                    .convert_intf_name(intf=group['device_id'].strip())

                continue

            result = p4.match(line)
            if not result:
                result = p7.match(line)

            if result:
                
                group = result.groupdict()
                device_dict['local_interface'] = Common\
                    .convert_intf_name(intf=group['local_interface'].strip())
                device_dict['hold_time'] = int(group['hold_time'])
                device_dict['capability'] = group['capability'].strip()
                if group['platform']:
                    device_dict['platform'] = group['platform'].strip()
                elif not group['platform']:
                    device_dict['platform'] = ''

                device_dict['port_id'] = Common\
                    .convert_intf_name(intf=group['port_id'].strip())
                continue

            result = p5.match(line)
            if result:
                device_id_index += 1

                device_dict = parsed_dict.setdefault('cdp', {})\
                    .setdefault('index', {}).setdefault(device_id_index, {})

                group = result.groupdict()

                device_dict['device_id'] = group['device_id'].strip()
                device_dict['local_interface'] = Common\
                    .convert_intf_name(intf=group['local_interface'].strip())
                device_dict['hold_time'] = int(group['hold_time'])
                device_dict['capability'] = group['capability'].strip()
                if group['platform']:
                    device_dict['platform'] = group['platform'].strip()
                elif not group['platform']:
                    device_dict['platform'] = ''
                continue

        return parsed_dict


class ShowCdpNeighborsDetailSchema(MetaParser):
    ''' Schema for:
        * 'show cdp neighbors detail'
    '''

    schema = {
        'total_entries_displayed': int,
        Optional('index'): {
            Any():
                {'device_id': str,
                 Optional('system_name'): str,
                 'platform': str,
                 'capabilities': str,
                 'local_interface': str,
                 'port_id': str,
                 'hold_time': int,
                 Optional('software_version'): str,
                 Optional('physical_location'): str,
                 'interface_addresses':
                    {Any():
                        {Optional('type'): str, }, },
                 'management_addresses':
                    {Any():
                        {Optional('type'): str, }, },
                 Optional('duplex_mode'): str,
                 Optional('advertisement_ver'): int,
                 Optional('native_vlan'): str,
                 Optional('vtp_management_domain'): str},
        },
    }

# =======================================
# Parser for 'show cdp neighbors details'
# =======================================
class ShowCdpNeighborsDetail(ShowCdpNeighborsDetailSchema):
    cli_command = ['show cdp neighbors detail', 'show cdp neighbors interface {interface} detail']
    exclude = ['hold_time']

    def cli(self, output=None, interface=None):

        if output is None:
            if interface:
                cmd = self.cli_command[1].format(interface=interface)
            else:
                cmd = self.cli_command[0]

            out = self.device.execute(cmd)
        else:
            out = output

        # Device ID: R7(9QBDKB58F76)
        deviceid_re = re.compile(r'Device\s+ID:\s*(?P<device_id>\S+)')

        #System Name:swor96
        system_name_re = re.compile(r''
            r'System\s*Name\s*:\s*(?P<system_name>\S+)')

        # Platform: N9K-9000v,  Capabilities: Router Switch CVTA phone port
        # Platform: ISR4451-X/K9, Capabilities: Router Switch IGMP Filtering
        platf_cap_re = re.compile(r'Platform:\s*(?P<platform>[\S\s]+),\s*Capabilities:\s*(?P<capabilities>[\S\s]+)')

        # Interface: GigabitEthernet0/0,  Port ID (outgoing port): mgmt0
        # Interface: Ethernet1/1, Port ID (outgoing port): Ethernet1/2
        interface_port_re = re.compile(r'Interface:\s*'
                                        r'(?P<interface>[\w\s\-\/\/]+)\s*\,'
                                        r'*\s*Port\s*ID\s*[\(\w\)\s]+:\s*'
                                        r'(?P<port_id>\S+)')

        # Native VLAN: 42
        native_vlan_re = re.compile(r'Native\s*VLAN\s*:\s*'
                                    r'(?P<native_vlan>\d+)')

        # VTP Management Domain: 'Accounting Group'
        vtp_management_domain_re = re.compile(r''
            r'VTP\s*Management\s*Domain\s*:\s*\W*'
            r'(?P<vtp_management_domain>([a-zA-Z\s]+))\W*')

        # Holdtime : 126 sec
        hold_time_re = re.compile(r'Holdtime\s*:\s*\s*(?P<hold_time>\d+)')

        # advertisement version: 2
        advertver_re = re.compile(r'Advertisement\s*Version:\s*'
                                    r'(?P<advertisement_ver>\d+)')

        # Cisco IOS Software, IOSv Software (VIOS-ADVENTERPRISEK9-M), Version 15.7(3)M3, RELEASE SOFTWARE (fc2)
        software_version_re = re.compile(r'(?P<software_version>[\s\S]+)')

        # Physical Location: snmplocation
        physical_location_re = re.compile(r''
            r'Physical\s*Location\s*:\s*(?P<physical_location>\S*)')

        # Duplex: full
        # Duplex Mode: half
        duplex_re = re.compile(r'Duplex\s*(Mode)*:\s*(?P<duplex_mode>\w+)')

        # Regexes for Flags:
        # Version:
        software_version_flag_re = re.compile(r'Version\s*:\s*')
        # Mgmt address(es):
        mngaddress_re = re.compile(r'Mgmt\s*address\s*\([\w]+\)\s*\:\s*')
        # Interface address(es):
        interface_address_re = re.compile(r''
                    r'Interface\s*address\s*\(\w+\)\s*\:\s*')        

        # IPv6 address: FE80::203:E3FF:FE6A:BF81  (link-local)
        # IPv6 address: 2001:DB8:1000:8A10::C0A8:BC06  (global unicast)
        ipv6_address_re = re.compile(r'IPv6\s*Address\s*:\s*(?P<ip_address>\S+)'
                                    r'\s*\((?P<type>[\s\w\-]+)\)')
        # IPv4 address: 172.16.1.204
        ipv4_address_re = re.compile(r'\S*IPv4\s*'
                            r'Address:\s*(?P<ip_address>\S*)')

        # 0 or 1 flags
        interface_address_flag = 0
        management_address_flag = 0
        software_version_flag = 0

        parsed_dict = {}
        index_device = 0
        sw_version = []

        for line in out.splitlines():
            line = line.strip()

            result = deviceid_re.match(line)

            if result:
                index_device += 1
                parsed_dict['total_entries_displayed'] = index_device

                devices_dict = parsed_dict.setdefault('index', {})\
                    .setdefault(index_device, {})

                device_id = result.group('device_id')
                devices_dict['device_id'] = device_id
                management_address_flag = 0

                # Init keys
                devices_dict['duplex_mode'] = ''
                devices_dict['vtp_management_domain'] = ''
                devices_dict['native_vlan'] = ''
                devices_dict['physical_location'] = ''
                devices_dict['system_name'] = ''
                devices_dict['management_addresses'] = {}
                devices_dict['interface_addresses'] = {}

                continue

            result = system_name_re.match(line)
            if result:
                devices_dict['system_name'] = result.group('system_name')
                continue

            result = platf_cap_re.match(line)
            if result:
                platf_cap_dict = result.groupdict()

                devices_dict['capabilities'] = \
                    platf_cap_dict['capabilities']
                devices_dict['platform'] = \
                    platf_cap_dict['platform']

                interface_address_flag = 0

                continue

            result = interface_port_re.match(line)

            if result:
                interface_port_dict = result.groupdict()
                devices_dict['port_id'] = \
                    interface_port_dict['port_id']
                devices_dict['local_interface'] = \
                    interface_port_dict['interface']
                continue

            result = hold_time_re.match(line)

            if result:
                devices_dict['hold_time'] = \
                    int(result.group('hold_time'))
                continue

            if mngaddress_re.match(line):
                management_address_flag = 1

            if interface_address_re.match(line):
                interface_address_flag = 1

            result = ipv4_address_re.match(line)

            if result:
                ip_address = result.group('ip_address')

                if management_address_flag:
                    devices_dict['management_addresses']\
                        [ip_address] = {}

                if interface_address_flag:
                    devices_dict['interface_addresses']\
                        [ip_address] = {}

                continue

            result = ipv6_address_re.match(line)
            if result:
                ipv6_address_dict = result.groupdict()

                if management_address_flag:
                    devices_dict['management_addresses']\
                        [ipv6_address_dict['ip_address']] = \
                        {'type': ipv6_address_dict['type']}

                if interface_address_flag:
                    devices_dict['interface_addresses']\
                        [ipv6_address_dict['ip_address']] = \
                        {'type': ipv6_address_dict['type']}

                continue
            
            result = advertver_re.match(line)
            if result:
                devices_dict['advertisement_ver'] = \
                    int(result.group('advertisement_ver'))
                continue

            if software_version_flag_re.match(line):
                software_version_flag = 1
                continue

            if software_version_flag:
                if line and not advertver_re.match(line):

                    sw_version.append(line)
                    continue
                elif not line or advertver_re.match(line):

                    parsed_sw_ver = '\n'.join(sw_version)
                    
                    result = software_version_re.match(parsed_sw_ver)
                    if not result:
                        continue

                    devices_dict['software_version'] = \
                        result.group('software_version')
                    software_version_flag = 0
                    sw_version.clear()

            result = advertver_re.match(line)
            if result:
                devices_dict['advertisement_ver'] = \
                    int(result.group('advertisement_ver'))

                continue

            result = native_vlan_re.match(line)
            if result:
                devices_dict['native_vlan'] = \
                    result.group('native_vlan')
                continue

            result = physical_location_re.match(line)
            if result:
                devices_dict['physical_location'] = \
                    result.group('physical_location')

            result = vtp_management_domain_re.match(line)

            if result:
                devices_dict['vtp_management_domain'] = \
                    result.group('vtp_management_domain')
                continue

            result = duplex_re.match(line)
            if result:
                devices_dict['duplex_mode'] = \
                    result.group('duplex_mode')
                continue

        return parsed_dict
