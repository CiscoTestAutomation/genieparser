''' show_flow.py

IOSXE parsers for the following show commands:
    * show flow monitor {name} cache | count {match}
    * show flow monitor {name} cache format table
    * show flow exporter statistics
    * show flow exporter {exporter} statistics
    * show flow monitor {flow_monitor_name} statistics
    * show flow monitor
    * show flow monitor sdwan_flow_monitor cache filter interface input <> ipv4 source address <>
    * 'show flow monitor {name} cache filter {ip_version} source address {src_addr} {ip_version} destination address {dst_addr} format table'
    * 'show flow monitor {monitor_name} cache sort application name top {top_count}'
    * 'show flow monitor {monitor_name} cache sort connection {connetion_type} counter bytes network long top {top_count}'
'''

# Python
import re

# Metaparser
from genie.metaparser import MetaParser
from genie.metaparser.util.schemaengine import (
    Any, Or, ListOf, Optional, And, Default, Use,
)

# Common
from genie.libs.parser.utils.common import Common


class ShowFlowMonitorCacheCountSchema(MetaParser):
    """Schema for 'show flow monitor {name} cache | count {match}'."""

    schema = {'line_count': int}


class ShowFlowMonitorCacheCount(ShowFlowMonitorCacheCountSchema):
    """Parser for 'show flow monitor {name} cache | count {match}'."""

    cli_command = 'show flow monitor {name} cache | count {match}'

    def cli(self, name, match, output=None):
        if output is None:
            output = self.device.execute(
                self.cli_command.format(name=name, match=match))
        result = {}
        # Number of lines which match regexp = 10
        p1 = re.compile(
            r'^Number of lines which match regexp = (?P<count>\d+)$')
        for line in output.splitlines():
            m = p1.fullmatch(line.strip())
            if m:
                result['line_count'] = int(m.group('count'))
        return result

# =========================================================
# Schema for 'show flow monitor {name} cache format table'
# =========================================================
class ShowFlowMonitorSchema(MetaParser):
    ''' Schema for "show flow monitor {name} cache format table" '''

    schema = {
        'cache_type': str,
        'cache_size': int,
        'current_entries': int,
        Optional('high_water_mark'): int,
        'flows_added': int,
        'flows_aged': int,
        Optional('ipv4_src_addr'): {
            Any(): {
                'ipv4_dst_addr': {
                    Any(): {
                        'index': {
                            Any(): {
                                'trns_src_port': int,
                                'trns_dst_port': int,
                                Optional('ip_tos'): str,
                                Optional('ip_port'): int,
                                Optional('bytes_long'): int,
                                'pkts_long': int,
                                Optional('time_abs_first'): str,
                                Optional('time_abs_last'): str,
                                Optional('bytes_layer2_long'): int,
                                Optional('intf_input'): str,
                                Optional('ip_prot'): int,
                            }
                        }
                    }
                }
            }
        },
        Optional('datalink_mac_src_addr'): {
            Any(): {
                'datalink_mac_dst_addr': {
                    Any(): {
                        'bytes_long': int,
                        'time_abs_first': str,
                        'time_abs_last': str,
                        'bytes_layer2_long': int
                    }
                }
            }
        }
    }

# =========================================================
# Parser for 'show flow monitor {name} cache format table'
# =========================================================
class ShowFlowMonitor(ShowFlowMonitorSchema):
    ''' Parser for
      "show flow monitor {name} cache format table"
    '''

    cli_command = 'show flow monitor {name} cache format table'

    def cli(self, name="", output=None):
        if output is None:
            cmd = self.cli_command.format(name=name)
            out = self.device.execute(cmd)
        else:
            out = output

        # Init vars
        ret_dict = {}
        dst_addr_index = {}

        # Cache type:                               Normal (Platform cache)
        p1 = re.compile(r'^Cache +type: +(?P<cache_type>[\S\s]+)$')

        # Cache size:                                   16
        p2 = re.compile(r'^Cache +size: +(?P<cache_size>\d+)$')

        # Current entries:                               1
        p3 = re.compile(r'^Current +entries: +(?P<current_entries>\d+)$')

        # High Watermark:                                1
        p4 = re.compile(r'^High +Watermark: +(?P<high_water_mark>\d+)$')

        # Flows added:                                   1
        p5 = re.compile(r'^Flows +added: +(?P<flows_added>\d+)$')

        # Flows aged:                                   0
        p6 = re.compile(r'^Flows +aged: +(?P<flows_aged>\d+)$')

        # 10.4.1.10         10.4.10.1                    0              0  0xC0         89                   100 
        p7 = re.compile(r'^(?P<ipv4_src_addr>\S+)\s+(?P<ipv4_dst_addr>\S+)\s+(?P<trns_src_port>\d+)\s+(?P<trns_dst_port>\d+)\s+(?P<ip_tos>\S+)\s+(?P<ip_port>\d+)\s+(?P<bytes_long>\d+)\s+(?P<pkts_long>\d+)$')

        # 102.1.1.52       101.1.1.52                   0              0  Po10                       61                     1    11:22:19.297   11:22:19.297                     0                    1
        p8 = re.compile(r'^(?P<ipv4_src_addr>\S+)\s+'
                 r'(?P<ipv4_dst_addr>\S+)\s+'
                 r'(?P<trns_src_port>\d+)\s+'
                 r'(?P<trns_dst_port>\d+)\s+'
                 r'(?P<intf_input>\S+)\s+'
                 r'(?P<ip_prot>\d+)\s+'
                 r'(?P<pkts_long>\d+)\s+'
                 r'(?P<time_abs_first>\S+)\s+'
                 r'(?P<time_abs_last>\S+)\s+'
                 r'(?P<bytes_layer2_long>\d+)$')
        #0000.0000.002E               0000.0001.0101                              19596    05:36:26.968   05:37:30.968                 27264
        p9 = re.compile(
            r'^(?P<datalink_mac_src_addr>[0-9A-Fa-f\.]+)\s+'
            r'(?P<datalink_mac_dst_addr>[0-9A-Fa-f\.]+)\s+'
            r'(?P<bytes_long>\d+)\s+'
            r'(?P<time_abs_first>\d{2}:\d{2}:\d{2}\.\d{3})\s+'
            r'(?P<time_abs_last>\d{2}:\d{2}:\d{2}\.\d{3})\s+'
            r'(?P<bytes_layer2_long>\d+)$'
        )


        for line in out.splitlines():

            line = line.strip()

            # Cache type:                               Normal (Platform cache)
            m = p1.match(line)
            if m:
                group = m.groupdict()
                ret_dict.update({'cache_type': group['cache_type']})
                continue

            # Cache size:                                   16
            m = p2.match(line)
            if m:
                group = m.groupdict()
                ret_dict.update({'cache_size': int(group['cache_size'])})
                continue

            # Current entries:                               1
            m = p3.match(line)
            if m:
                group = m.groupdict()
                ret_dict.update({'current_entries': int(group['current_entries'])})
                continue

            # High Watermark:                                1
            m = p4.match(line)
            if m:
                group = m.groupdict()
                ret_dict.update({'high_water_mark': int(group['high_water_mark'])})
                continue

            # Flows added:                                   1
            m = p5.match(line)
            if m:
                group = m.groupdict()
                ret_dict.update({'flows_added': int(group['flows_added'])})
                continue

            # Flows aged:                                   0
            m = p6.match(line)
            if m:
                group = m.groupdict()
                ret_dict.update({'flows_aged': int(group['flows_aged'])})
                continue

            # 10.4.1.10         10.4.10.1                    0              0  0xC0         89                   100                     1
            # 102.1.1.52       101.1.1.52                   0              0  Po10                       61                     1    11:22:19.297   11:22:19.297                     0                    1
            m = p7.match(line) or p8.match(line)
            if m:
                group = m.groupdict()

                index = dst_addr_index.get(group['ipv4_dst_addr'], 0) + 1

                ipv4_dst_addr_dict = ret_dict.setdefault('ipv4_src_addr', {}).\
                    setdefault(group['ipv4_src_addr'], {}).\
                    setdefault('ipv4_dst_addr', {}).\
                    setdefault(group['ipv4_dst_addr'], {}).\
                    setdefault('index', {}).\
                    setdefault(index, {})
                ipv4_dst_addr_dict.update({'trns_src_port': int(group['trns_src_port'])})
                ipv4_dst_addr_dict.update({'trns_dst_port': int(group['trns_dst_port'])})
                if 'intf_input' in group:
                    ipv4_dst_addr_dict.update({'intf_input': group['intf_input']})
                if 'ip_prot' in group:
                    ipv4_dst_addr_dict.update({'ip_prot': int(group['ip_prot'])})
                if 'ip_port' in group:
                    ipv4_dst_addr_dict.update({'ip_port': int(group['ip_port'])})
                ipv4_dst_addr_dict.update({'pkts_long': int(group['pkts_long'])})
                if 'time_abs_first' in group:
                    ipv4_dst_addr_dict.update({'time_abs_first': group['time_abs_first']})
                if 'time_abs_last' in group:
                    ipv4_dst_addr_dict.update({'time_abs_last': group['time_abs_last']})
                if 'bytes_layer2_long' in group:
                    ipv4_dst_addr_dict.update({'bytes_layer2_long': int(group['bytes_layer2_long'])})
                if 'ip_tos' in group:
                    ipv4_dst_addr_dict.update({'ip_tos': group['ip_tos']})
                if 'bytes_long' in group:
                    ipv4_dst_addr_dict.update({'bytes_long': int(group['bytes_long'])})

                dst_addr_index.update({group['ipv4_dst_addr']: index})

                continue
            #0000.0000.002E               0000.0001.0101                              19596    05:36:26.968   05:37:30.968                 27264
            m = p9.match(line)
            if m:
                group = m.groupdict()
                mac_dst_addr_dict = ret_dict.setdefault('datalink_mac_src_addr', {}) \
                    .setdefault(group['datalink_mac_src_addr'], {}) \
                    .setdefault('datalink_mac_dst_addr', {}) \
                    .setdefault(group['datalink_mac_dst_addr'], {})


                mac_dst_addr_dict.update({
                    'bytes_long': int(group['bytes_long']),
                    'time_abs_first': group['time_abs_first'],
                    'time_abs_last': group['time_abs_last'],
                    'bytes_layer2_long': int(group['bytes_layer2_long'])
                })
                continue
    
        return ret_dict

# =========================================================
# Schema for 'show flow monitor {name} cache'
# =========================================================
class ShowFlowMonitorCacheSchema(MetaParser):
    ''' Schema for
        "show flow monitor {name} cache"
        "show flow monitor {name} cache format record"
    '''

    schema = {
        Optional('monitor_name'): str,
        Optional('no_cache'): bool,
        Optional('cache_type'): str,
        Optional('cache_size'): int,
        Optional('current_entries'): int,
        Optional('high_water_mark'): int,
        Optional('flows_added'): int,
        Optional('flows_aged'): {
            'total': int,
            Optional('active_timeout_secs'): int,
            Optional('active_timeout'): int,
            Optional('inactive_timeout_secs'): int,
            Optional('inactive_timeout'): int,
            Optional('event_aged'): int,
            Optional('watermark_aged'): int,
            Optional('emergency_aged'): int,
        },
        Optional('entries'): {
            Any(): {
                Optional('ip_vrf_id_input'): str,
                Optional('ipv4_src_addr'): str,
                Optional('ipv4_dst_addr'): str,
                Optional('intf_input'): str,
                Optional('intf_output'): str,
                Optional('pkts'): int,
                Optional('ipv6_src_addr'): str,
                Optional('ipv6_dst_addr'): str,
                Optional('trns_src_port'): int,
                Optional('trns_dst_port'): int,
                Optional('flow_direction'): str,
                Optional('vxlan_vni_id'): str,
                Optional('vxlan_vtep_input'): str,
                Optional('vxlan_vtep_output'): str,
                Optional('ip_protocol'): int,
                Optional('ip_tos'): str,
                Optional('ipv4_nxt_hop'): str,
                Optional('ipv4_src_mask'): str,
                Optional('ipv4_dst_mask'): str,
                Optional('tcp_flags'): str,
                Optional('counter_bytes'): int,
                Optional('counter_pkts_long'): int,
                Optional('application_name'): str,
                Optional('connection_server_packets_counter'): int,
                Optional('connection_client_packets_counter'): int,
                Optional('timestamp_abs_first'): str,
                Optional('timestamp_abs_last'): str,
                Optional('timestamp_first'): str,
                Optional('timestamp_last'): str,
                Optional('flow_sampler'): int,
                Optional('src_as'): int,
                Optional('dst_as'): int,
                Optional('fw_fw_event'): int,
                Optional('datalink_ethertype'): str,
                Optional('datalink_vlan_input'): str,
                Optional('datalink_mac_src_input'): str,
                Optional('datalink_mac_dst_input'): str,
                Optional('interface_input'): str,
                Optional('interface_output'): str,
                Optional('datalink_mac_dst_output'): str,
                Optional('connection_initiator'): str,
                Optional('connection_server_nw_bytes_counter'): int,
                Optional('connection_client_nw_bytes_counter'): int,
                Optional('mpls_label_1'): str,
                Optional('mpls_label_1_ttl'): int,
                Optional('mpls_label_1_exp_bits'): int,
                Optional('mpls_label_1_type'): int,
                Optional('ipv4_pw_dst_addr'): str,
            },
        },
        Optional('proto_entries'): {
            Any(): {
                'ip_src_addr': str,
                'ip_dst_addr': str,
                'src_port': int,
                'dst_port': int,
                'ip_port': int,
            }
        },
    }

# =========================================================
# Parser for 'show flow monitor {name} cache'
# =========================================================
class ShowFlowMonitorCache(ShowFlowMonitorCacheSchema):
    ''' Parser for
        "show flow monitor {name} cache"
        "show flow monitor {name} cache filter ipv4 {address_direction1} address {address1} ipv4 {address_direction2} address {address2}"
    '''

    cli_command = [
        'show flow monitor {name} cache',
        'show flow monitor {name} cache filter ipv4 {address_direction1} address {address1} ipv4 {address_direction2} address {address2}'
        ]

    def cli(self, name, address_direction1=None,address1=None,address_direction2=None,address2=None,target='active',output=None, timeout=300):
        if output is None:
            if address_direction1 and address1 and address_direction2 and address2:
                cmd = self.cli_command[1].format(name=name, address_direction1=address_direction1, address_direction2=address_direction2, address1=address1, address2=address2)
                output = self.device.execute(cmd,target=target, timeout=timeout)
            else:                
                output = self.device.execute(self.cli_command[0].format(name=name), timeout=timeout)

        # Init vars
        ret_dict = {}
        index = 0
        entry_dict = {}

        # Some fields (e.g. IPV4 SOURCE ADDRESS, IPV6 SOURCE ADDRESS,
        # DATALINK ETHERTYPE, DATALINK MAC SOURCE ADDRESS INPUT) mark the
        # start of an entry block. When such a field reappears, it means a
        # new entry has begun. The helper below uses the entry dict itself
        # as the source of truth -- no shared mutable closure state -- and
        # returns the (entry_dict, index) pair the caller should now use.
        def next_entry(entries_parent, current_entry, current_index, field_name):
            if not current_entry or field_name in current_entry:
                # Port-first records historically start at zero.
                if current_entry or field_name != 'trns_src_port':
                    current_index += 1
                current_entry = entries_parent.setdefault(
                    'entries', {}).setdefault(current_index, {})
            return current_entry, current_index

        # Cache type:                               Normal (Platform cache)
        p1 = re.compile(r'^Cache +type: +(?P<cache_type>[\S\s]+)$')

        # Cache size:                                   16
        p2 = re.compile(r'^Cache +size: +(?P<cache_size>\d+)$')

        # Current entries:                               1
        p3 = re.compile(r'^Current +entries: +(?P<current_entries>\d+)$')

        # High Watermark:                                1
        p4 = re.compile(r'^High +Watermark: +(?P<high_water_mark>\d+)$')

        # Flows added:                                   1
        p5 = re.compile(r'^Flows +added: +(?P<flows_added>\d+)$')

        # Flows aged:                                   0
        p6 = re.compile(r'^Flows +aged: +(?P<flows_aged>\d+)$')

        # - Inactive timeout    (    15 secs)         15
        # - Event aged                                 0
        # - Watermark aged                             6
        # - Emergency aged                             0
        p7 = re.compile(r'^- +(?P<key>[\S\s]+?)( +\( +(?P<secs>\d+) +secs\))? +(?P<value>\d+)$')

        # 0   (DEFAULT)   192.168.189.254    192.168.189.253    Null   Te0/0/0.1003     2
        p8 = re.compile(r'^(?P<ip_vrf_id_input>\d+ +\(\S+\)) +(?P<ipv4_src_addr>\S+) '
                        r'+(?P<ipv4_dst_addr>\S+) +(?P<intf_input>\S+) '
                        r'+(?P<intf_output>\S+) +(?P<pkts>\d+)$')

        # 30.1.1.6         224.0.0.5                    0              0       89
        p8_1 = re.compile(r'^(?P<ip_src_addr>\S+) +(?P<ip_dst_addr>\S+) +(?P<src_port>\d+) +(?P<dst_port>\d+) +(?P<ip_port>\d+)$')

        # IP VRF ID INPUT:           0          (DEFAULT)
        p9 = re.compile(r'^IP VRF ID INPUT: +(?P<id>[\S\s]+)$')

        # IPV4 SOURCE ADDRESS:       192.168.189.254
        # ipv4 source address:        106.0.0.2
        p10 = re.compile(r'^IPV4 SOURCE ADDRESS: +(?P<src>\S+)$', re.IGNORECASE)

        # IPV4 DESTINATION ADDRESS:  192.168.189.253
        # ipv4 destination address:  107.0.0.2
        p11 = re.compile(r'^IPV4 DESTINATION ADDRESS: +(?P<dst>\S+)$', re.IGNORECASE)

        # interface input:           Null
        p12 = re.compile(r'^interface input: +(?P<input>\S+)$')

        # interface output:          Te0/0/0.1003
        p13 = re.compile(r'^interface output: +(?P<output>\S+)$')

        # counter packets:           3
        p14 = re.compile(r'^counter packets: +(?P<pkts>\d+)$')

        # IPV6 SOURCE ADDRESS:       BBBB:172:51:15::11
        p15 = re.compile(r'^IPV6 SOURCE ADDRESS: +(?P<ipv6_src_addr>\S+)$')

        # IPV6 DESTINATION ADDRESS:  BBBB:172:51:15::111
        p16 = re.compile(r'^IPV6 DESTINATION ADDRESS: +(?P<ipv6_dst_addr>\S+)$')

        # TRNS SOURCE PORT:          0
        p17 = re.compile(r'^TRNS SOURCE PORT: +(?P<trns_src_port>\d+)$')

        # TRNS DESTINATION PORT:     0
        p18 = re.compile(r'^TRNS DESTINATION PORT: +(?P<trns_dst_port>\d+)$')

        # FLOW DIRECTION:            Input
        # flow direction:                           Input
        p19 = re.compile(r'^FLOW DIRECTION: +(?P<flow_direction>\S+)$', re.IGNORECASE)

        # VXLAN VXLAN VNID:          20015
        p20 = re.compile(r'^VXLAN VXLAN VNID: +(?P<vxlan_vni_id>\S+)$')

        # VXLAN VXLAN VTEP INPUT:    172.11.1.22
        p21 = re.compile(r'^VXLAN VXLAN VTEP INPUT: +(?P<vxlan_vtep_input>\S+)$')

        # VXLAN VXLAN VTEP OUTPUT:   172.11.1.1
        p22 = re.compile(r'^VXLAN VXLAN VTEP OUTPUT: +(?P<vxlan_vtep_output>\S+)$')

        # IP PROTOCOL:               1
        # ip protocol:               17
        p23 = re.compile(r'^IP PROTOCOL: +(?P<ip_protocol>\d+)$', re.IGNORECASE)

        # ipv4 next hop address:     0.0.0.0
        p24 = re.compile(r'^ipv4 next hop address: +(?P<ipv4_nxt_hop>\S+)$')

        # ipv4 source mask:          /0
        p25 = re.compile(r'^ipv4 source mask: +(?P<ipv4_src_mask>\S+)$')

        # ipv4 destination mask:     /0
        p26 = re.compile(r'^ipv4 destination mask: +(?P<ipv4_dst_mask>\S+)$')

        # tcp flags:                 0x00
        # TCP FLAGS:                 0x10
        p27 = re.compile(r'^tcp flags: +(?P<tcp_flags>\S+)$', re.IGNORECASE)

        # MPLS LABEL 1 TTL:           255
        p_mpls_ttl = re.compile(r'^MPLS LABEL 1 TTL: +(?P<mpls_label_1_ttl>\d+)$', re.IGNORECASE)

        # MPLS LABEL 1 EXPERIMENTAL-BITS:  6
        p_mpls_exp = re.compile(r'^MPLS LABEL 1 EXPERIMENTAL-BITS: +(?P<mpls_label_1_exp_bits>\d+)$', re.IGNORECASE)

        # MPLS LABEL 1 TYPE:          0
        p_mpls_type = re.compile(r'^MPLS LABEL 1 TYPE: +(?P<mpls_label_1_type>\d+)$', re.IGNORECASE)

        # MPLS LABEL 1:               6001   /6*
        p_mpls_label = re.compile(r'^MPLS LABEL 1: +(?P<mpls_label_1>\S+(?: +\S+)*)$', re.IGNORECASE)

        # IPV4 PW DEST ADDRESS:       0.0.0.0
        p_pw_dst = re.compile(r'^IPV4 PW DEST ADDRESS: +(?P<ipv4_pw_dst_addr>\S+)$', re.IGNORECASE)

        # counter bytes long:        192
        p28 = re.compile(r'^counter bytes long: +(?P<counter_bytes>\d+)$')
        
        # counter bytes:             54700 (short format without "long")
        p28_short = re.compile(r'^counter bytes: +(?P<counter_bytes>\d+)$')

        # counter packets long:      3
        p29 = re.compile(r'^counter packets long: +(?P<counter_pkts_long>\S+)$')

        # timestamp abs first:       07:50:06.900
        p30 = re.compile(r'^timestamp abs first: +(?P<timestamp_abs_first>\S+)$')

        # timestamp abs last:        07:50:58.900
        p31 = re.compile(r'^timestamp abs last: +(?P<timestamp_abs_last>\S+)$')
        
        # timestamp first:           21:27:54.059 (short format without "abs")
        p30_short = re.compile(r'^timestamp first: +(?P<timestamp_first>\S+)$')

        # timestamp last:            22:13:24.055 (short format without "abs")
        p31_short = re.compile(r'^timestamp last: +(?P<timestamp_last>\S+)$')

        # IP TOS:                     0x14
        # ip tos:                     0xB4
        p32 = re.compile(r'^IP TOS:\s+(?P<ip_tos>\S+)$', re.IGNORECASE)
        
        # FLOW SAMPLER ID:           0
        p32_flow_sampler = re.compile(r'^FLOW SAMPLER ID: +(?P<flow_sampler>\d+)$', re.IGNORECASE)
        
        # ip source as:              0
        p32_src_as = re.compile(r'^ip source as: +(?P<src_as>\d+)$', re.IGNORECASE)
        
        # ip destination as:         0
        p32_dst_as = re.compile(r'^ip destination as: +(?P<dst_as>\d+)$', re.IGNORECASE)

        #fw fw event:                 1
        p33 = re.compile(r'^fw fw event: +(?P<fw_fw_event>\S+)$')

        #DATALINK ETHERTYPE:                      0xFFFF
        p34 = re.compile(r'^DATALINK ETHERTYPE:\s+(?P<datalink_ethertype>[\w\s]+)$')

        # DATALINK VLAN INPUT:                     0
        p35 = re.compile(r'^DATALINK VLAN INPUT:\s+(?P<datalink_vlan_input>[\w\s]+)$')
        
        # DATALINK MAC SOURCE ADDRESS INPUT:       0011.0000.0010
        p36 = re.compile(r'^DATALINK MAC SOURCE ADDRESS INPUT:\s+(?P<datalink_mac_src_input>[\w\s\.]+)$')

        # DATALINK MAC DESTINATION ADDRESS INPUT:       0011.0000.0010
        p37 = re.compile(r'^DATALINK MAC DESTINATION ADDRESS INPUT:\s+(?P<datalink_mac_dst_input>[\w\s\.]+)$')

        # INTERFACE INPUT:                         Po31
        p38 = re.compile(r'^INTERFACE INPUT:\s+(?P<interface_input>[\w\.\/]+)$')

        # INTERFACE OUTPUT:                        Gi0/1/4
        p38a = re.compile(r'^INTERFACE OUTPUT:\s+(?P<interface_output>[\w\.\/]+)$')

        # DATALINK MAC DESTINATION ADDRESS OUTPUT:  1000.0E2A.4F57
        p39 = re.compile(r'^DATALINK MAC DESTINATION ADDRESS OUTPUT:\s+(?P<datalink_mac_dst_output>[\w\s\.]+)$')
        
        # connection initiator:                     Reverse initiator
        p40 = re.compile(r'^connection initiator:\s+(?P<connection_initiator>.*)$')

        # connection server network bytes counter:  495314
        p41 = re.compile(r'^connection server network bytes counter:\s+(?P<connection_server_nw_bytes_counter>\d+)$')
        
        # connection client network bytes counter:  0
        p42 = re.compile(r'^connection client network bytes counter:\s+(?P<connection_client_nw_bytes_counter>\d+)$')   

        # % Flow Monitor: 'MONITOR_IN' has no cache.
        p43 = re.compile(
            r"^% Flow Monitor: '(?P<monitor_name>[^']+)' has no cache\.$")

        # CONNECTION IPV4 INITIATOR ADDRESS:        31.4.0.110
        p44 = re.compile(
            r'^CONNECTION IPV4 INITIATOR ADDRESS:\s+(?P<ipv4_src_addr>\S+)$')

        # CONNECTION IPV4 RESPONDER ADDRESS:        203.0.113.2
        p45 = re.compile(
            r'^CONNECTION IPV4 RESPONDER ADDRESS:\s+(?P<ipv4_dst_addr>\S+)$')

        # CONNECTION INITIATOR PORT:                41009
        p46 = re.compile(
            r'^CONNECTION INITIATOR PORT:\s+(?P<trns_src_port>\d+)$')

        # CONNECTION RESPONDER PORT:                53
        p47 = re.compile(
            r'^CONNECTION RESPONDER PORT:\s+(?P<trns_dst_port>\d+)$')

        # APPLICATION NAME:                         port dns
        p48 = re.compile(
            r'^APPLICATION NAME:\s+(?P<application_name>.+)$')

        # connection server packets counter:        0
        # connection client packets counter:        203
        p49 = re.compile(
            r'^(?P<key>connection (?:server|client) packets counter):\s+'
            r'(?P<value>\d+)$')

        for line in output.splitlines():
            line = line.strip()

            # Cache type:                               Normal (Platform cache)
            m = p1.match(line)
            if m:
                group = m.groupdict()
                ret_dict.update({'cache_type': group['cache_type']})
                continue

            # Cache size:                                   16
            m = p2.match(line)
            if m:
                group = m.groupdict()
                ret_dict.update({'cache_size': int(group['cache_size'])})
                continue

            # Current entries:                               1
            m = p3.match(line)
            if m:
                group = m.groupdict()
                ret_dict.update({'current_entries': int(group['current_entries'])})
                continue

            # High Watermark:                                1
            m = p4.match(line)
            if m:
                group = m.groupdict()
                ret_dict.update({'high_water_mark': int(group['high_water_mark'])})
                continue

            # Flows added:                                   1
            m = p5.match(line)
            if m:
                group = m.groupdict()
                ret_dict.update({'flows_added': int(group['flows_added'])})
                continue

            # Flows aged:                                   0
            m = p6.match(line)
            if m:
                group = m.groupdict()
                aged_dict = ret_dict.setdefault('flows_aged', {})
                aged_dict.update({'total': int(group['flows_aged'])})
                continue

            # - Inactive timeout    (    15 secs)         15
            m = p7.match(line)
            if m:
                group = m.groupdict()
                key = group['key'].lower().replace(' ', '_')
                aged_dict.update({key: int(group['value'])})

                secs = group['secs']
                if secs:
                    aged_dict.update({key + '_secs': int(secs)})
                continue

            # 0   (DEFAULT)   192.168.189.254    192.168.189.253    Null   Te0/0/0.1003     2
            m = p8.match(line)
            if m:
                index += 1
                group = m.groupdict()
                entry_dict = ret_dict.setdefault('entries', {}).setdefault(index, {})

                entry_dict.update({'ip_vrf_id_input': group['ip_vrf_id_input']})
                entry_dict.update({'ipv4_src_addr': group['ipv4_src_addr']})
                entry_dict.update({'ipv4_dst_addr': group['ipv4_dst_addr']})
                entry_dict.update({'intf_input': Common.convert_intf_name(group['intf_input'])})
                entry_dict.update({'intf_output': Common.convert_intf_name(group['intf_output'])})
                entry_dict.update({'pkts': int(group['pkts'])})
                continue

            # 30.1.1.6         224.0.0.5                    0              0       89
            m = p8_1.match(line)
            if m:
                index += 1
                group = m.groupdict()
                entry_dict = ret_dict.setdefault('proto_entries', {}).setdefault(index, {})
                entry_dict.update({'ip_src_addr': group['ip_src_addr']})
                entry_dict.update({'ip_dst_addr': group['ip_dst_addr']})
                entry_dict.update({'src_port': int(group['src_port'])})
                entry_dict.update({'dst_port': int(group['dst_port'])})
                entry_dict.update({'ip_port': int(group['ip_port'])})
                continue

            # IP VRF ID INPUT:           0          (DEFAULT)
            m = p9.match(line)
            if m:
                index += 1
                group = m.groupdict()
                entry_dict = ret_dict.setdefault('entries', {}).setdefault(index, {})
                entry_dict.update({'ip_vrf_id_input': group['id']})
                continue

            # IPV4 SOURCE ADDRESS:       192.168.189.254
            m = p10.match(line)
            if m:
                entry_dict, index = next_entry(ret_dict, entry_dict, index, 'ipv4_src_addr')
                entry_dict['ipv4_src_addr'] = m.group('src')
                continue

            # IPV4 DESTINATION ADDRESS:  192.168.189.253
            # ipv4 destination address:  107.0.0.2
            m = p11.match(line)
            if m:
                entry_dict, index = next_entry(ret_dict, entry_dict, index, 'ipv4_dst_addr')
                entry_dict['ipv4_dst_addr'] = m.group('dst')
                continue

            # interface input:           Null
            m = p12.match(line)
            if m:
                group = m.groupdict()
                entry_dict.update({'intf_input': Common.convert_intf_name(group['input'])})
                continue

            # interface output:          Te0/0/0.1003
            m = p13.match(line)
            if m:
                group = m.groupdict()
                entry_dict.update({'intf_output': Common.convert_intf_name(group['output'])})
                continue

            # counter packets:           3
            m = p14.match(line)
            if m:
                group = m.groupdict()
                entry_dict.update({'pkts': int(group['pkts'])})
                continue

            # IPV6 SOURCE ADDRESS:  BBBB:172:51:15::11
            m = p15.match(line)
            if m:
                entry_dict, index = next_entry(ret_dict, entry_dict, index, 'ipv6_src_addr')
                entry_dict['ipv6_src_addr'] = m.group('ipv6_src_addr')
                continue

            # IPV6 DESTINATION ADDRESS:  BBBB:172:51:15::111
            m = p16.match(line)
            if m:
                group = m.groupdict()
                entry_dict.update({'ipv6_dst_addr': group['ipv6_dst_addr']})
                continue

            # TRNS SOURCE PORT:          1
            m = p17.match(line)
            if m:
                group = m.groupdict()
                entry_dict, index = next_entry(
                    ret_dict, entry_dict, index, 'trns_src_port')
                entry_dict.update({'trns_src_port': int(group['trns_src_port'])})
                continue

            # TRNS DESTINATION PORT:     100
            m = p18.match(line)
            if m:
                group = m.groupdict()
                entry_dict.update({'trns_dst_port': int(group['trns_dst_port'])})
                continue

            # FLOW DIRECTION:            Input
            m = p19.match(line)
            if m:
                group = m.groupdict()
                entry_dict.update({'flow_direction': group['flow_direction']})
                continue

            # VXLAN VXLAN VNID:          20015
            m = p20.match(line)
            if m:
                group = m.groupdict()
                entry_dict.update({'vxlan_vni_id': group['vxlan_vni_id']})
                continue

            # VXLAN VXLAN VTEP INPUT:    172.11.1.2
            m = p21.match(line)
            if m:
                group = m.groupdict()
                entry_dict.update({'vxlan_vtep_input': group['vxlan_vtep_input']})
                continue

            # VXLAN VXLAN VTEP OUTPUT:   172.11.1.1
            m = p22.match(line)
            if m:
                group = m.groupdict()
                entry_dict.update({'vxlan_vtep_output': group['vxlan_vtep_output']})
                continue

            # IP PROTOCOL:               6
            m = p23.match(line)
            if m:
                group = m.groupdict()
                entry_dict.update({'ip_protocol': int(group['ip_protocol'])})
                continue

            # ipv4 next hop address:     0.0.0.0
            m = p24.match(line)
            if m:
                group = m.groupdict()
                entry_dict.update({'ipv4_nxt_hop': group['ipv4_nxt_hop']})
                continue

            # ipv4 source mask:          /0
            m = p25.match(line)
            if m:
                group = m.groupdict()
                entry_dict.update({'ipv4_src_mask': group['ipv4_src_mask']})
                continue

            # ipv4 destination mask:     /0
            m = p26.match(line)
            if m:
                group = m.groupdict()
                entry_dict.update({'ipv4_dst_mask': group['ipv4_dst_mask']})
                continue

            # tcp flags:                 0x00
            # TCP FLAGS:                 0x10
            m = p27.match(line)
            if m:
                group = m.groupdict()
                entry_dict.update({'tcp_flags': group['tcp_flags']})
                continue

            # MPLS LABEL 1 TTL:           255
            m = p_mpls_ttl.match(line)
            if m:
                group = m.groupdict()
                entry_dict.update({'mpls_label_1_ttl': int(group['mpls_label_1_ttl'])})
                continue

            # MPLS LABEL 1 EXPERIMENTAL-BITS:  6
            m = p_mpls_exp.match(line)
            if m:
                group = m.groupdict()
                entry_dict.update({'mpls_label_1_exp_bits': int(group['mpls_label_1_exp_bits'])})
                continue

            # MPLS LABEL 1 TYPE:          0
            m = p_mpls_type.match(line)
            if m:
                group = m.groupdict()
                entry_dict.update({'mpls_label_1_type': int(group['mpls_label_1_type'])})
                continue

            # MPLS LABEL 1:               6001   /6*
            m = p_mpls_label.match(line)
            if m:
                group = m.groupdict()
                entry_dict.update({'mpls_label_1': group['mpls_label_1']})
                continue

            # IPV4 PW DEST ADDRESS:       0.0.0.0
            m = p_pw_dst.match(line)
            if m:
                group = m.groupdict()
                entry_dict.update({'ipv4_pw_dst_addr': group['ipv4_pw_dst_addr']})
                continue

            # counter bytes long:        4991616
            m = p28.match(line)
            if m:
                group = m.groupdict()
                entry_dict.update({'counter_bytes': int(group['counter_bytes'])})
                continue

            # counter bytes:             54700 (short format without "long")
            m = p28_short.match(line)
            if m:
                group = m.groupdict()
                entry_dict.update({'counter_bytes': int(group['counter_bytes'])})
                continue

            # counter packets long:      38997
            m = p29.match(line)
            if m:
                group = m.groupdict()
                entry_dict.update({'counter_pkts_long': int(group['counter_pkts_long'])})
                continue

            # timestamp abs first:       07:49:20.900
            m = p30.match(line)
            if m:
                group = m.groupdict()
                entry_dict.update({'timestamp_abs_first': group['timestamp_abs_first']})
                continue

            # timestamp abs last:        07:51:29.900
            m = p31.match(line)
            if m:
                group = m.groupdict()
                entry_dict.update({'timestamp_abs_last': group['timestamp_abs_last']})
                continue
            
            # timestamp first:           21:27:54.059 (short format without "abs")
            m = p30_short.match(line)
            if m:
                group = m.groupdict()
                entry_dict.update({'timestamp_first': group['timestamp_first']})
                continue
            
            # timestamp last:            22:13:24.055 (short format without "abs")
            m = p31_short.match(line)
            if m:
                group = m.groupdict()
                entry_dict.update({'timestamp_last': group['timestamp_last']})
                continue
            
            # IP TOS:                     0x14
            m = p32.match(line)
            if m:
                group = m.groupdict()
                entry_dict.update({'ip_tos': group['ip_tos']})
                continue
            
            # FLOW SAMPLER ID:           0
            m = p32_flow_sampler.match(line)
            if m:
                group = m.groupdict()
                entry_dict.update({'flow_sampler': int(group['flow_sampler'])})
                continue
            
            # ip source as:              0
            m = p32_src_as.match(line)
            if m:
                group = m.groupdict()
                entry_dict.update({'src_as': int(group['src_as'])})
                continue
            
            # ip destination as:         0
            m = p32_dst_as.match(line)
            if m:
                group = m.groupdict()
                entry_dict.update({'dst_as': int(group['dst_as'])})
                continue

            #fw fw event:                 1
            m = p33.match(line)
            if m:
                group = m.groupdict()
                entry_dict.update({'fw_fw_event': int(group['fw_fw_event'])})
                continue

            #DATALINK ETHERTYPE:                      0xFFFF
            m = p34.match(line)
            if m:
                entry_dict, index = next_entry(ret_dict, entry_dict, index, 'datalink_ethertype')
                entry_dict['datalink_ethertype'] = m.group('datalink_ethertype')
                continue

            # DATALINK VLAN INPUT:                     0
            m = p35.match(line)
            if m:
                if not entry_dict:
                    entry_dict = ret_dict.setdefault('entries', {}).setdefault(index, {})
                entry_dict['datalink_vlan_input'] = m.group('datalink_vlan_input')
                continue

            # DATALINK MAC SOURCE ADDRESS INPUT:       0011.0000.0010
            m = p36.match(line)
            if m:
                entry_dict, index = next_entry(ret_dict, entry_dict, index, 'datalink_mac_src_input')
                entry_dict['datalink_mac_src_input'] = m.group('datalink_mac_src_input')
                continue

            # DATALINK MAC DESTINATION ADDRESS INPUT:       0011.0000.0010
            m = p37.match(line)
            if m:
                group = m.groupdict()
                entry_dict.update({'datalink_mac_dst_input': group['datalink_mac_dst_input']})
                continue

            # INTERFACE INPUT:                         Po31
            m = p38.match(line)
            if m:
                group = m.groupdict()
                entry_dict.update({'interface_input': group['interface_input']})
                continue

            # INTERFACE OUTPUT:                        Gi0/1/4
            m = p38a.match(line)
            if m:
                group = m.groupdict()
                # Only save interface_output if interface_input was also present
                if 'interface_input' in entry_dict:
                    entry_dict.update({'interface_output': group['interface_output']})
                continue

            # DATALINK MAC DESTINATION ADDRESS OUTPUT:    1000.0E2A.4F57
            m = p39.match(line)
            if m:
                group = m.groupdict()
                entry_dict = ret_dict.setdefault('entries', {}).setdefault(index, {})
                entry_dict.update({'datalink_mac_dst_output': group['datalink_mac_dst_output']})
                continue
            
            # connection initiator:                     Reverse initiator
            m = p40.match(line)
            if m:
                group = m.groupdict()
                entry_dict.update({'connection_initiator': group['connection_initiator']})
                continue
        
            # connection server network bytes counter:  495314    
            m = p41.match(line)
            if m:
                group = m.groupdict()
                entry_dict.update({'connection_server_nw_bytes_counter': int(group['connection_server_nw_bytes_counter'])})
                continue
                
            # connection client network bytes counter:  0    
            m = p42.match(line)
            if m:
                group = m.groupdict()
                entry_dict.update({'connection_client_nw_bytes_counter': int(group['connection_client_nw_bytes_counter'])})
                continue

            # % Flow Monitor: 'MONITOR_IN' has no cache.
            m = p43.match(line)
            if m:
                ret_dict.update(monitor_name=m.group('monitor_name'),
                                no_cache=True)
                continue

            # CONNECTION IPV4 INITIATOR ADDRESS:        31.4.0.110
            m = p44.match(line)
            if m:
                entry_dict, index = next_entry(
                    ret_dict, entry_dict, index, 'ipv4_src_addr')
                entry_dict.setdefault('ipv4_src_addr', m.group('ipv4_src_addr'))
                continue

            # CONNECTION IPV4 RESPONDER ADDRESS:        203.0.113.2
            m = p45.match(line)
            if m:
                entry_dict.setdefault('ipv4_dst_addr', m.group('ipv4_dst_addr'))
                continue

            # CONNECTION INITIATOR PORT:                41009
            m = p46.match(line)
            if m:
                entry_dict.setdefault('trns_src_port',
                                      int(m.group('trns_src_port')))
                continue

            # CONNECTION RESPONDER PORT:                53
            m = p47.match(line)
            if m:
                entry_dict.setdefault('trns_dst_port',
                                      int(m.group('trns_dst_port')))
                continue

            # APPLICATION NAME:                         port dns
            m = p48.match(line)
            if m:
                entry_dict.update(m.groupdict())
                continue

            # connection client packets counter:        203
            m = p49.match(line)
            if m:
                key = m.group('key').lower().replace(' ', '_')
                entry_dict[key] = int(m.group('value'))
                continue

        # Built-in records may omit totals but retain both endpoint counters.
        for entry in ret_dict.get('entries', {}).values():
            if 'counter_pkts_long' not in entry and (
                    'connection_server_packets_counter' in entry or
                    'connection_client_packets_counter' in entry):
                entry['counter_pkts_long'] = (
                    entry.get('connection_server_packets_counter', 0) +
                    entry.get('connection_client_packets_counter', 0))
            if 'counter_bytes' not in entry and (
                    'connection_server_nw_bytes_counter' in entry or
                    'connection_client_nw_bytes_counter' in entry):
                entry['counter_bytes'] = (
                    entry.get('connection_server_nw_bytes_counter', 0) +
                    entry.get('connection_client_nw_bytes_counter', 0))
        return ret_dict

class ShowFlowMonitorCacheRecord(ShowFlowMonitorCache):
    ''' Parser for
        "show flow monitor {name} cache format record"
    '''

    cli_command = 'show flow monitor {name} cache format record'

    def cli(self, name, output=None):
        if output is None:
            out = self.device.execute(self.cli_command.format(name=name))
        else:
            out = output

        return super().cli(name=name, output=out)


# =================================================================================================================================
# Schema for:
#  * 'show flow monitor {name} cache sort counter bytes layer2 long top {value} format table'
#  * 'show flow monitor {name} cache sort counter bytes long top {value} format table'
#  * 'show flow monitor {name} cache sort counter packets long top {value} format table'
#  * 'show flow monitor {name} cache sort flow direction top {value} format table'
#  * 'show flow monitor {name} cache sort timestamp absolute {time} top {value} format table'
#  * 'show flow monitor {name} cache sort datalink dot1q priority top {value} format table'
#  * 'show flow monitor {name} cache sort datalink dot1q vlan {direction} top {value} format table'
#  * 'show flow monitor {name} cache sort datalink ethertype top {value} format table'
#  * 'show flow monitor {name} cache sort datalink mac {destination} address {direction} top {value} format table'
#  * 'show flow monitor {name} cache sort datalink vlan {direction} top {value} format table'
#  * 'show flow monitor {name} cache sort ipv4 {destination} address top {value} format table'
#  * 'show flow monitor {name} cache sort ipv4 protocol top {value} format table'
#  * 'show flow monitor {name} cache sort ipv4 tos top {value} format table'
#  * 'show flow monitor {name} cache sort ipv4 ttl top {value} format table'
#  * 'show flow monitor {name} cache sort ipv4 version top {value} format table'
#  * 'show flow monitor {name} cache sort ipv6 {destination} address top {value} format table'
#  * 'show flow monitor {name} cache sort ipv6 protocol top {value} format table'
#  * 'show flow monitor {name} cache sort ipv6 hop-limit top {value} format table'
#  * 'show flow monitor {name} cache sort ipv6 traffic-class top {value} format table'
#  * 'show flow monitor {name} cache sort ipv6 version top {value} format table'
#  * 'show flow monitor {name} cache sort transport tcp flags top {value} format table'
#  * 'show flow monitor {name} cache sort transport {port} top {value} format table'

#  * 'show flow monitor {name} cache sort {order} counter bytes layer2 long top {value} format table'
#  * 'show flow monitor {name} cache sort {order} counter bytes long top {value} format table'
#  * 'show flow monitor {name} cache sort {order} counter packets long top {value} format table'
#  * 'show flow monitor {name} cache sort {order} flow direction top {value} format table'
#  * 'show flow monitor {name} cache sort {order} timestamp absolute {time} top {value} format table'
#  * 'show flow monitor {name} cache sort {order} datalink dot1q priority top {value} format table'
#  * 'show flow monitor {name} cache sort {order} datalink dot1q vlan {direction} top {value} format table'
#  * 'show flow monitor {name} cache sort {order} datalink ethertype top {value} format table'
#  * 'show flow monitor {name} cache sort {order} datalink mac {destination} address {direction} top {value} format table'
#  * 'show flow monitor {name} cache sort {order} datalink vlan {direction} top {value} format table'
#  * 'show flow monitor {name} cache sort {order} ipv4 {destination} address top {value} format table'
#  * 'show flow monitor {name} cache sort {order} ipv4 protocol top {value} format table'
#  * 'show flow monitor {name} cache sort {order} ipv4 tos top {value} format table'
#  * 'show flow monitor {name} cache sort {order} ipv4 ttl top {value} format table'
#  * 'show flow monitor {name} cache sort {order} ipv4 version top {value} format table'
#  * 'show flow monitor {name} cache sort {order} ipv6 {destination} address top {value} format table'
#  * 'show flow monitor {name} cache sort {order} ipv6 protocol top {value} format table'
#  * 'show flow monitor {name} cache sort {order} ipv6 hop-limit top {value} format table'
#  * 'show flow monitor {name} cache sort {order} ipv6 traffic-class top {value} format table'
#  * 'show flow monitor {name} cache sort {order} ipv6 version top {value} format table'
#  * 'show flow monitor {name} cache sort {order} transport tcp flags top {value} format table'
#  * 'show flow monitor {name} cache sort {order} transport {port} top {value} format table'
# =================================================================================================================================
class ShowFlowMonitorCacheSortOrderSchema(MetaParser):
    ''' Schema for:
            * 'show flow monitor {name} cache sort counter bytes layer2 long top {value} format table'
            * 'show flow monitor {name} cache sort counter bytes long top {value} format table'
            * 'show flow monitor {name} cache sort counter packets long top {value} format table'
            * 'show flow monitor {name} cache sort flow direction top {value} format table'
            * 'show flow monitor {name} cache sort timestamp absolute {time} top {value} format table'
            * 'show flow monitor {name} cache sort datalink dot1q priority top {value} format table'
            * 'show flow monitor {name} cache sort datalink dot1q vlan {direction} top {value} format table'
            * 'show flow monitor {name} cache sort datalink ethertype top {value} format table'
            * 'show flow monitor {name} cache sort datalink mac {destination} address {direction} top {value} format table'
            * 'show flow monitor {name} cache sort datalink vlan {direction} top {value} format table'
            * 'show flow monitor {name} cache sort ipv4 {destination} address top {value} format table'
            * 'show flow monitor {name} cache sort ipv4 protocol top {value} format table'
            * 'show flow monitor {name} cache sort ipv4 tos top {value} format table'
            * 'show flow monitor {name} cache sort ipv4 ttl top {value} format table'
            * 'show flow monitor {name} cache sort ipv4 version top {value} format table'
            * 'show flow monitor {name} cache sort ipv6 {destination} address top {value} format table'
            * 'show flow monitor {name} cache sort ipv6 protocol top {value} format table'
            * 'show flow monitor {name} cache sort ipv6 hop-limit top {value} format table'
            * 'show flow monitor {name} cache sort ipv6 traffic-class top {value} format table'
            * 'show flow monitor {name} cache sort ipv6 version top {value} format table'
            * 'show flow monitor {name} cache sort transport tcp flags top {value} format table'
            * 'show flow monitor {name} cache sort transport {port} top {value} format table'

            * 'show flow monitor {name} cache sort {order} counter bytes layer2 long top {value} format table'
            * 'show flow monitor {name} cache sort {order} counter bytes long top {value} format table'
            * 'show flow monitor {name} cache sort {order} counter packets long top {value} format table'
            * 'show flow monitor {name} cache sort {order} flow direction top {value} format table'
            * 'show flow monitor {name} cache sort {order} timestamp absolute {time} top {value} format table'
            * 'show flow monitor {name} cache sort {order} datalink dot1q priority top {value} format table'
            * 'show flow monitor {name} cache sort {order} datalink dot1q vlan {direction} top {value} format table'
            * 'show flow monitor {name} cache sort {order} datalink ethertype top {value} format table'
            * 'show flow monitor {name} cache sort {order} datalink mac {destination} address {direction} top {value} format table'
            * 'show flow monitor {name} cache sort {order} datalink vlan {direction} top {value} format table'
            * 'show flow monitor {name} cache sort {order} ipv4 {destination} address top {value} format table'
            * 'show flow monitor {name} cache sort {order} ipv4 protocol top {value} format table'
            * 'show flow monitor {name} cache sort {order} ipv4 tos top {value} format table'
            * 'show flow monitor {name} cache sort {order} ipv4 ttl top {value} format table'
            * 'show flow monitor {name} cache sort {order} ipv4 version top {value} format table'
            * 'show flow monitor {name} cache sort {order} ipv6 {destination} address top {value} format table'
            * 'show flow monitor {name} cache sort {order} ipv6 protocol top {value} format table'
            * 'show flow monitor {name} cache sort {order} ipv6 hop-limit top {value} format table'
            * 'show flow monitor {name} cache sort {order} ipv6 traffic-class top {value} format table'
            * 'show flow monitor {name} cache sort {order} ipv6 version top {value} format table'
            * 'show flow monitor {name} cache sort {order} transport tcp flags top {value} format table'
            * 'show flow monitor {name} cache sort {order} transport {port} top {value} format table'
    '''
    schema = {
        "processed_flow": int,
        "aggregated_flow": int,
        "showing_flow": int,
        Optional('datalink_flows'): {
            Any(): {
                'datalink_ethertype': str,
                Optional('datalink_vlan_input'): int,
                Optional('datalink_dot1q_vlan_input'): int,
                Optional('datalink_mac_source_address_input'): str,
                Optional('datalink_mac_destination_address_input'): str,
                Optional('datalink_dot1q_vlan_output'): int,
                Optional('datalink_mac_destination_address_output'): str,
                Optional('datalink_vlan_output'): int,
                'datalink_dot1q_priority': int,
                'bytes_long': int,
                'pkts_long': int,
                'time_abs_first': str,
                'time_abs_last': str,
                'bytes_layer2_long': int,
            }
        },
        Optional('ipv4_src_addr'): {
            Any(): {
                'ipv4_dst_addr': {
                    Any(): {
                        'index': {
                            Any(): {
                                Optional('trns_src_port'): int,
                                Optional('trns_dst_port'): int,
                                Optional('flow_dirn'): str,
                                Optional('ip_version'): int,
                                Optional('ip_tos'): str,
                                Optional('ip_prot'): int,
                                Optional('ip_ttl'): int,
                                Optional('tcp_flags'): str,
                                Optional('bytes_long'): int,
                                Optional('pkts_long'): int,
                                Optional('time_abs_first'): str,
                                Optional('time_abs_last'): str,
                                Optional('bytes_layer2_long'): int,
                            }
                        }
                    }
                }
            }
        },
        Optional('ipv6_src_addr'): {
            Any(): {
                'ipv6_dst_addr': {
                    Any(): {
                        'index': {
                            Any(): {
                                Optional('trns_src_port'): int,
                                Optional('trns_dst_port'): int,
                                Optional('flow_dirn'): str,
                                Optional('ip_version'): int,
                                Optional('ip_prot'): int,
                                Optional('ip_tos'): str,
                                Optional('ip_ttl'): int,
                                Optional('tcp_flags'): str,
                                Optional('bytes_long'): int,
                                Optional('pkts_long'): int,
                                Optional('time_abs_first'): str,
                                Optional('time_abs_last'): str,
                                Optional('bytes_layer2_long'): int,
                            }
                        }
                    }
                }
            }
        }
    }


# ===================================================================================================================================
# Super Parser for:
#  * 'show flow monitor {name} cache sort counter bytes layer2 long top {value} format table'
#  * 'show flow monitor {name} cache sort counter bytes long top {value} format table'
#  * 'show flow monitor {name} cache sort counter packets long top {value} format table'
#  * 'show flow monitor {name} cache sort flow direction top {value} format table'
#  * 'show flow monitor {name} cache sort timestamp absolute {time} top {value} format table'
#  * 'show flow monitor {name} cache sort datalink dot1q priority top {value} format table'
#  * 'show flow monitor {name} cache sort datalink dot1q vlan {direction} top {value} format table'
#  * 'show flow monitor {name} cache sort datalink ethertype top {value} format table'
#  * 'show flow monitor {name} cache sort datalink mac {destination} address {direction} top {value} format table'
#  * 'show flow monitor {name} cache sort datalink vlan {direction} top {value} format table'
#  * 'show flow monitor {name} cache sort ipv4 {destination} address top {value} format table'
#  * 'show flow monitor {name} cache sort ipv4 protocol top {value} format table'
#  * 'show flow monitor {name} cache sort ipv4 tos top {value} format table'
#  * 'show flow monitor {name} cache sort ipv4 ttl top {value} format table'
#  * 'show flow monitor {name} cache sort ipv4 version top {value} format table'
#  * 'show flow monitor {name} cache sort ipv6 {destination} address top {value} format table'
#  * 'show flow monitor {name} cache sort ipv6 protocol top {value} format table'
#  * 'show flow monitor {name} cache sort ipv6 hop-limit top {value} format table'
#  * 'show flow monitor {name} cache sort ipv6 traffic-class top {value} format table'
#  * 'show flow monitor {name} cache sort ipv6 version top {value} format table'
#  * 'show flow monitor {name} cache sort transport tcp flags top {value} format table'
#  * 'show flow monitor {name} cache sort transport {port} top {value} format table'

#  * 'show flow monitor {name} cache sort {order} counter bytes layer2 long top {value} format table'
#  * 'show flow monitor {name} cache sort {order} counter bytes long top {value} format table'
#  * 'show flow monitor {name} cache sort {order} counter packets long top {value} format table'
#  * 'show flow monitor {name} cache sort {order} flow direction top {value} format table'
#  * 'show flow monitor {name} cache sort {order} timestamp absolute {time} top {value} format table'
#  * 'show flow monitor {name} cache sort {order} datalink dot1q priority top {value} format table'
#  * 'show flow monitor {name} cache sort {order} datalink dot1q vlan {direction} top {value} format table'
#  * 'show flow monitor {name} cache sort {order} datalink ethertype top {value} format table'
#  * 'show flow monitor {name} cache sort {order} datalink mac {destination} address {direction} top {value} format table'
#  * 'show flow monitor {name} cache sort {order} datalink vlan {direction} top {value} format table'
#  * 'show flow monitor {name} cache sort {order} ipv4 {destination} address top {value} format table'
#  * 'show flow monitor {name} cache sort {order} ipv4 protocol top {value} format table'
#  * 'show flow monitor {name} cache sort {order} ipv4 tos top {value} format table'
#  * 'show flow monitor {name} cache sort {order} ipv4 ttl top {value} format table'
#  * 'show flow monitor {name} cache sort {order} ipv4 version top {value} format table'
#  * 'show flow monitor {name} cache sort {order} ipv6 {destination} address top {value} format table'
#  * 'show flow monitor {name} cache sort {order} ipv6 protocol top {value} format table'
#  * 'show flow monitor {name} cache sort {order} ipv6 hop-limit top {value} format table'
#  * 'show flow monitor {name} cache sort {order} ipv6 traffic-class top {value} format table'
#  * 'show flow monitor {name} cache sort {order} ipv6 version top {value} format table'
#  * 'show flow monitor {name} cache sort {order} transport tcp flags top {value} format table'
#  * 'show flow monitor {name} cache sort {order} transport {port} top {value} format table'
# ===================================================================================================================================
class ShowFlowMonitorCacheSortOrderSuperParser(ShowFlowMonitorCacheSortOrderSchema):
    ''' Parser for:
            * 'show flow monitor {name} cache sort counter bytes layer2 long top {value} format table'
            * 'show flow monitor {name} cache sort counter bytes long top {value} format table'
            * 'show flow monitor {name} cache sort counter packets long top {value} format table'
            * 'show flow monitor {name} cache sort flow direction top {value} format table'
            * 'show flow monitor {name} cache sort timestamp absolute {time} top {value} format table'
            * 'show flow monitor {name} cache sort datalink dot1q priority top {value} format table'
            * 'show flow monitor {name} cache sort datalink dot1q vlan {direction} top {value} format table'
            * 'show flow monitor {name} cache sort datalink ethertype top {value} format table'
            * 'show flow monitor {name} cache sort datalink mac {destination} address {direction} top {value} format table'
            * 'show flow monitor {name} cache sort datalink vlan {direction} top {value} format table'
            * 'show flow monitor {name} cache sort ipv4 {destination} address top {value} format table'
            * 'show flow monitor {name} cache sort ipv4 protocol top {value} format table'
            * 'show flow monitor {name} cache sort ipv4 tos top {value} format table'
            * 'show flow monitor {name} cache sort ipv4 ttl top {value} format table'
            * 'show flow monitor {name} cache sort ipv4 version top {value} format table'
            * 'show flow monitor {name} cache sort ipv6 {destination} address top {value} format table'
            * 'show flow monitor {name} cache sort ipv6 protocol top {value} format table'
            * 'show flow monitor {name} cache sort ipv6 hop-limit top {value} format table'
            * 'show flow monitor {name} cache sort ipv6 traffic-class top {value} format table'
            * 'show flow monitor {name} cache sort ipv6 version top {value} format table'
            * 'show flow monitor {name} cache sort transport tcp flags top {value} format table'
            * 'show flow monitor {name} cache sort transport {port} top {value} format table'

            * 'show flow monitor {name} cache sort {order} counter bytes layer2 long top {value} format table'
            * 'show flow monitor {name} cache sort {order} counter bytes long top {value} format table'
            * 'show flow monitor {name} cache sort {order} counter packets long top {value} format table'
            * 'show flow monitor {name} cache sort {order} flow direction top {value} format table'
            * 'show flow monitor {name} cache sort {order} timestamp absolute {time} top {value} format table'
            * 'show flow monitor {name} cache sort {order} datalink dot1q priority top {value} format table'
            * 'show flow monitor {name} cache sort {order} datalink dot1q vlan {direction} top {value} format table'
            * 'show flow monitor {name} cache sort {order} datalink ethertype top {value} format table'
            * 'show flow monitor {name} cache sort {order} datalink mac {destination} address {direction} top {value} format table'
            * 'show flow monitor {name} cache sort {order} datalink vlan {direction} top {value} format table'
            * 'show flow monitor {name} cache sort {order} ipv4 {destination} address top {value} format table'
            * 'show flow monitor {name} cache sort {order} ipv4 protocol top {value} format table'
            * 'show flow monitor {name} cache sort {order} ipv4 tos top {value} format table'
            * 'show flow monitor {name} cache sort {order} ipv4 ttl top {value} format table'
            * 'show flow monitor {name} cache sort {order} ipv4 version top {value} format table'
            * 'show flow monitor {name} cache sort {order} ipv6 {destination} address top {value} format table'
            * 'show flow monitor {name} cache sort {order} ipv6 protocol top {value} format table'
            * 'show flow monitor {name} cache sort {order} ipv6 hop-limit top {value} format table'
            * 'show flow monitor {name} cache sort {order} ipv6 traffic-class top {value} format table'
            * 'show flow monitor {name} cache sort {order} ipv6 version top {value} format table'
            * 'show flow monitor {name} cache sort {order} transport tcp flags top {value} format table'
            * 'show flow monitor {name} cache sort {order} transport {port} top {value} format table'
    '''

    cli_command = ['show flow monitor {name} cache sort counter bytes long top {value} format table',
                   'show flow monitor {name} cache sort counter bytes layer2 long top {value} format table',
                   'show flow monitor {name} cache sort counter packets long top {value} format table',
                   'show flow monitor {name} cache sort flow direction top {value} format table',
                   'show flow monitor {name} cache sort timestamp absolute {time} top {value} format table',
                   'show flow monitor {name} cache sort datalink dot1q priority top {value} format table',
                   'show flow monitor {name} cache sort datalink dot1q vlan {direction} top {value} format table',
                   'show flow monitor {name} cache sort datalink ethertype top {value} format table',
                   'show flow monitor {name} cache sort datalink mac {destination} address {direction} top {value} format table',
                   'show flow monitor {name} cache sort datalink vlan {direction} top {value} format table',
                   'show flow monitor {name} cache sort ipv4 {destination} address top {value} format table',
                   'show flow monitor {name} cache sort ipv4 protocol top {value} format table',
                   'show flow monitor {name} cache sort ipv4 tos top {value} format table',
                   'show flow monitor {name} cache sort ipv4 ttl top {value} format table',
                   'show flow monitor {name} cache sort ipv4 version top {value} format table',
                   'show flow monitor {name} cache sort ipv6 {destination} address top {value} format table',
                   'show flow monitor {name} cache sort ipv6 protocol top {value} format table',
                   'show flow monitor {name} cache sort ipv6 hop-limit top {value} format table',
                   'show flow monitor {name} cache sort ipv6 traffic-class top {value} format table',
                   'show flow monitor {name} cache sort ipv6 version top {value} format table',
                   'show flow monitor {name} cache sort transport tcp flags top {value} format table',
                   'show flow monitor {name} cache sort transport {port} top {value} format table',

                   'show flow monitor {name} cache sort {order} counter bytes long top {value} format table',
                   'show flow monitor {name} cache sort {order} counter bytes layer2 long top {value} format table',
                   'show flow monitor {name} cache sort {order} counter packets long top {value} format table',
                   'show flow monitor {name} cache sort {order} flow direction top {value} format table',
                   'show flow monitor {name} cache sort {order} timestamp absolute {time} top {value} format table',
                   'show flow monitor {name} cache sort {order} datalink dot1q priority top {value} format table',
                   'show flow monitor {name} cache sort {order} datalink dot1q vlan {direction} top {value} format table',
                   'show flow monitor {name} cache sort {order} datalink ethertype top {value} format table',
                   'show flow monitor {name} cache sort {order} datalink mac {destination} address {direction} top {value} format table',
                   'show flow monitor {name} cache sort {order} datalink vlan {direction} top {value} format table',
                   'show flow monitor {name} cache sort {order} ipv4 {destination} address top {value} format table',
                   'show flow monitor {name} cache sort {order} ipv4 protocol top {value} format table',
                   'show flow monitor {name} cache sort {order} ipv4 tos top {value} format table',
                   'show flow monitor {name} cache sort {order} ipv4 ttl top {value} format table',
                   'show flow monitor {name} cache sort {order} ipv4 version top {value} format table',
                   'show flow monitor {name} cache sort {order} ipv6 {destination} address top {value} format table',
                   'show flow monitor {name} cache sort {order} ipv6 protocol top {value} format table',
                   'show flow monitor {name} cache sort {order} ipv6 hop-limit top {value} format table',
                   'show flow monitor {name} cache sort {order} ipv6 traffic-class top {value} format table',
                   'show flow monitor {name} cache sort {order} ipv6 version top {value} format table',
                   'show flow monitor {name} cache sort {order} transport tcp flags top {value} format table',
                   'show flow monitor {name} cache sort {order} transport {port} top {value} format table']

    def cli(self, command=None,output=None, **kwargs):
        if output is None:
            output = self.device.execute(command)
        out = output
        ret_dict = {}
        datalink_flow_idx_counter = 0
        dst_addr_index = {}
        ipv6_addr_index = {}
        # Processed 1032 flows
        p1 = re.compile(r'^Processed (?P<processed_flow>[\d]+) flows?$')
        # Aggregated to 479 flows
        p2 = re.compile(r'^Aggregated to (?P<aggregated_flow>[\d]+) flows?$')
        # Showing the top 2 flows
        # Showing the top flow
        p3 = re.compile(r'^Showing the top (?P<showing_flow>[\d]+)?\s*flows?$')
        # 0xFFFF       20       0       0  0000.0000.0002               0000.0000.0001       4367276       8597    16:11:46.689   16:11:47.048       4367276
        p4 = re.compile(r'^(?P<datalink_ethertype>0x[0-9a-fA-F]+) +(?P<datalink_vlan_input>\d+) +(?P<datalink_dot1q_vlan_input>\d+) +'
                        r'(?P<datalink_dot1q_priority>\d+) +(?P<datalink_mac_source_address_input>\S+) +(?P<datalink_mac_destination_address_input>\S+) +(?P<bytes_long>\d+) +'
                        r'(?P<pkts_long>\S+) +(?P<time_abs_first>\S+) +(?P<time_abs_last>\S+) +(?P<bytes_layer2_long>\d+)$')
        # 0xFFFF       0       0  0000.0000.0001       0       42992928492       84631749    16:11:00.439   17:41:03.495       42992928492
        p5 = re.compile(
            r'^(?P<datalink_ethertype>0x[0-9a-fA-F]+) +'
            r'(?P<datalink_dot1q_vlan_output>\d+) +'
            r'(?P<datalink_dot1q_priority>\d+) +'
            r'(?P<datalink_mac_destination_address_output>\S+) +'
            r'(?P<datalink_vlan_output>\d+) +'
            r'(?P<bytes_long>\d+) +'
            r'(?P<pkts_long>\d+) +'
            r'(?P<time_abs_first>\S+) +'
            r'(?P<time_abs_last>\S+) +'
            r'(?P<bytes_layer2_long>\d+)$'
        )
        # 100.70.5.47      100.20.1.71       0       0  Input       4  0x00         61      64  0x0D       7165340       14105    17:16:54.066   19:46:58.909       7165340
        p6 = re.compile(r'^(?P<ipv4_src_addr>\S+) +(?P<ipv4_dst_addr>\S+) +'
                        r'(?P<trns_src_port>\d+) +(?P<trns_dst_port>\d+) +(?P<flow_dirn>\S+) +(?P<ip_version>\d+) +'
                        r'(?P<ip_tos>\S+) +(?P<ip_prot>\d+) +(?P<ip_ttl>\d+) +(?P<tcp_flags>\S+) +(?P<bytes_long>\d+) +'
                        r'(?P<pkts_long>\d+) +(?P<time_abs_first>\S+) +(?P<time_abs_last>\S+) +(?P<bytes_layer2_long>\d+)$')
        # 100:70::B46       100:20::75E       0       0  Input       6       59  0x00        64  0x00       7165340       14105    17:16:54.771   16:17:40.707       7165340
        p7 = re.compile(
                        r'^(?P<ipv6_src_addr>\S+)\s+(?P<ipv6_dst_addr>\S+)\s+'
                        r'(?P<trns_src_port>\d+)\s+(?P<trns_dst_port>\d+)\s+(?P<flow_dirn>\S+)\s+(?P<ip_version>6)\s+'
                        r'(?P<ip_prot>\d+)\s+(?P<ip_tos>\S+)\s+(?P<ip_ttl>\d+)\s+(?P<tcp_flags>\S+)\s+'
                        r'(?P<bytes_long>\d+)\s+(?P<pkts_long>\d+)\s+(?P<time_abs_first>\S+)\s+(?P<time_abs_last>\S+)\s+'
                        r'(?P<bytes_layer2_long>\d+)$')
        for line in out.splitlines():
            line = line.strip()
            # Processed 1032 flows
            m = p1.match(line)
            if m:
                group = m.groupdict()
                ret_dict.update({'processed_flow': int(group['processed_flow'])})
                continue
            # Aggregated to 479 flows
            m = p2.match(line)
            if m:
                group = m.groupdict()
                ret_dict.update({'aggregated_flow': int(group['aggregated_flow'])})
                continue
            # Showing the top 2 flows
            m = p3.match(line)
            if m:
                group = m.groupdict()
                showing_flow = group.get('showing_flow')
                if showing_flow:
                    ret_dict.update({'showing_flow': int(group['showing_flow'])})
                else:
                    ret_dict.update({'showing_flow': 1})
                continue
            # 0xFFFF       20       0       0  0000.0000.0002               0000.0000.0001       4367276       8597    16:11:46.689   16:11:47.048       4367276
            m = p4.match(line)
            if m:
                group = m.groupdict()
                datalink_flow_idx_counter += 1
                datalink_flows_dict = ret_dict.setdefault('datalink_flows', {})
                current_datalink_flow = datalink_flows_dict.setdefault(str(datalink_flow_idx_counter), {})
                current_datalink_flow.update({
                    'datalink_ethertype': group['datalink_ethertype'],
                    'datalink_vlan_input': int(group['datalink_vlan_input']),
                    'datalink_dot1q_vlan_input': int(group['datalink_dot1q_vlan_input']),
                    'datalink_dot1q_priority': int(group['datalink_dot1q_priority']),
                    'datalink_mac_source_address_input': group['datalink_mac_source_address_input'],
                    'datalink_mac_destination_address_input': group['datalink_mac_destination_address_input'],
                    'bytes_long': int(group['bytes_long']),
                    'pkts_long': int(group['pkts_long']),
                    'time_abs_first': group['time_abs_first'],
                    'time_abs_last': group['time_abs_last'],
                    'bytes_layer2_long': int(group['bytes_layer2_long']),
                })
                continue
            # 0xFFFF       0       0  0000.0000.0001       0       42992928492       84631749    16:11:00.439   17:41:03.495       42992928492
            m = p5.match(line)
            if m:
                group = m.groupdict()
                datalink_flow_idx_counter += 1
                datalink_flows_dict = ret_dict.setdefault('datalink_flows', {})
                current_datalink_flow = datalink_flows_dict.setdefault(str(datalink_flow_idx_counter), {})
                current_datalink_flow.update({
                    'datalink_ethertype': group['datalink_ethertype'],
                    'datalink_dot1q_vlan_output': int(group['datalink_dot1q_vlan_output']),
                    'datalink_dot1q_priority': int(group['datalink_dot1q_priority']),
                    'datalink_mac_destination_address_output': group['datalink_mac_destination_address_output'],
                    'datalink_vlan_output': int(group['datalink_vlan_output']),
                    'bytes_long': int(group['bytes_long']),
                    'pkts_long': int(group['pkts_long']),
                    'time_abs_first': group['time_abs_first'],
                    'time_abs_last': group['time_abs_last'],
                    'bytes_layer2_long': int(group['bytes_layer2_long']),
                })
                continue
            # 100.70.5.47      100.20.1.71       0       0  Input       4  0x00         61      64  0x0D       7165340       14105    17:16:54.066   19:46:58.909       7165340
            m = p6.match(line)
            if m:
                group = m.groupdict()
                index = dst_addr_index.get(group['ipv4_dst_addr'], 0) + 1
                ipv4_dst_addr_dict = ret_dict.setdefault('ipv4_src_addr', {}).\
                    setdefault(group['ipv4_src_addr'], {}).\
                    setdefault('ipv4_dst_addr', {}).\
                    setdefault(group['ipv4_dst_addr'], {}).\
                    setdefault('index', {}).\
                    setdefault(index, {})
                ipv4_dst_addr_dict.update({'trns_src_port': int(group['trns_src_port'])})
                ipv4_dst_addr_dict.update({'trns_dst_port': int(group['trns_dst_port'])})
                ipv4_dst_addr_dict.update({'flow_dirn': group['flow_dirn']})
                ipv4_dst_addr_dict.update({'ip_version': int(group['ip_version'])})
                ipv4_dst_addr_dict.update({'ip_tos': group['ip_tos']})
                ipv4_dst_addr_dict.update({'ip_prot': int(group['ip_prot'])})
                ipv4_dst_addr_dict.update({'ip_ttl': int(group['ip_ttl'])})
                ipv4_dst_addr_dict.update({'tcp_flags': group['tcp_flags']})
                ipv4_dst_addr_dict.update({'bytes_long': int(group['bytes_long'])})
                ipv4_dst_addr_dict.update({'pkts_long': int(group['pkts_long'])})
                ipv4_dst_addr_dict.update({'time_abs_first': group['time_abs_first']})
                ipv4_dst_addr_dict.update({'time_abs_last': group['time_abs_last']})
                ipv4_dst_addr_dict.update({'bytes_layer2_long': int(group['bytes_layer2_long'])})
                dst_addr_index.update({group['ipv4_dst_addr']: index})
                continue
        
            # 100:70::B46       100:20::75E       0       0  Input       6       59  0x00        64  0x00       7165340       14105    17:16:54.771   16:17:40.707       7165340
            m = p7.match(line)
            if m:
                group = m.groupdict()
                index = ipv6_addr_index.get(group['ipv6_dst_addr'], 0) + 1
                ipv6_dst_addr_dict = ret_dict.setdefault('ipv6_src_addr', {}).\
                    setdefault(group['ipv6_src_addr'], {}).\
                    setdefault('ipv6_dst_addr', {}).\
                    setdefault(group['ipv6_dst_addr'], {}).\
                    setdefault('index', {}).\
                    setdefault(index, {})
                ipv6_dst_addr_dict.update({
                    'trns_src_port': int(group['trns_src_port']),
                    'trns_dst_port': int(group['trns_dst_port']),
                    'flow_dirn': group['flow_dirn'],
                    'ip_version': int(group['ip_version']),
                    'ip_prot': int(group['ip_prot']),
                    'ip_tos': group['ip_tos'],
                    'ip_ttl': int(group['ip_ttl']),
                    'tcp_flags': group['tcp_flags'],
                    'bytes_long': int(group['bytes_long']),
                    'pkts_long': int(group['pkts_long']),
                    'time_abs_first': group['time_abs_first'],
                    'time_abs_last': group['time_abs_last'],
                    'bytes_layer2_long': int(group['bytes_layer2_long']),
                })
                ipv6_addr_index[group['ipv6_dst_addr']] = index
                continue
            
        return ret_dict


# ===================================================================================================================================
# Parser for:
# * 'show flow monitor {name} cache sort {order} counter bytes layer2 long top {value} format table'
# * 'show flow monitor {name} cache sort {order} counter bytes long top {value} format table'
# * 'show flow monitor {name} cache sort {order} counter packets long top {value} format table'

# * 'show flow monitor {name} cache sort counter bytes long top {value} format table'
# * 'show flow monitor {name} cache sort counter bytes layer2 long top {value} format table'
# * 'show flow monitor {name} cache sort counter packets long top {value} format table'
# ===================================================================================================================================
class ShowFlowMonitorCacheSortOrderCounter(ShowFlowMonitorCacheSortOrderSuperParser, ShowFlowMonitorCacheSortOrderSchema):
    ''' Parser for:
            * 'show flow monitor {name} cache sort {order} counter bytes layer2 long top {value} format table'
            * 'show flow monitor {name} cache sort {order} counter bytes long top {value} format table'
            * 'show flow monitor {name} cache sort {order} counter packets long top {value} format table'

            * 'show flow monitor {name} cache sort counter bytes long top {value} format table'
            * 'show flow monitor {name} cache sort counter bytes layer2 long top {value} format table'
            * 'show flow monitor {name} cache sort counter packets long top {value} format table'

    '''

    cli_command = ['show flow monitor {name} cache sort {order} counter {counter_type} long top {value} format table',
                   'show flow monitor {name} cache sort {order} counter {counter_type} {layer2} long top {value} format table',

                   'show flow monitor {name} cache sort counter {counter_type} long top {value} format table',
                   'show flow monitor {name} cache sort counter {counter_type} {layer2} long top {value} format table']

    def cli(self, name, counter_type, value, layer2=False, order=None, output=None):
        if output is None:
            if order:
                if layer2:
                        cmd = self.cli_command[1].format(name=name, order=order, counter_type=counter_type, layer2="layer2", value=value)
                else:
                    cmd = self.cli_command[0].format(name=name, order=order, counter_type=counter_type, value=value)
            else:
                if layer2:
                        cmd = self.cli_command[1].format(name=name, counter_type=counter_type, layer2="layer2", value=value)
                else:
                    cmd = self.cli_command[0].format(name=name, counter_type=counter_type, value=value)
            show_output = self.device.execute(cmd)
        else:
            show_output = output
        
        # Call super
        return super().cli(output=show_output, command=cmd)

# ===================================================================================================================================
# Parser for:
# * 'show flow monitor {name} cache sort {order} flow direction top {value} format table'
# * 'show flow monitor {name} cache sort flow direction top {value} format table'
# ===================================================================================================================================
class ShowFlowMonitorCacheSortOrderFlow(ShowFlowMonitorCacheSortOrderSuperParser, ShowFlowMonitorCacheSortOrderSchema):
    ''' Parser for:
            * 'show flow monitor {name} cache sort {order} flow direction top {value} format table'
            * 'show flow monitor {name} cache sort flow direction top {value} format table'

    '''

    cli_command = ['show flow monitor {name} cache sort {order} flow direction top {value} format table',
                   'show flow monitor {name} cache sort flow direction top {value} format table']

    def cli(self, name, value, order=None, output=None):
        if output is None:
            if order:
                cmd = self.cli_command[1].format(name=name, value=value, order=order)
            else:
                cmd = self.cli_command[0].format(name=name, value=value)
            show_output = self.device.execute(cmd)
        else:
            show_output = output
        
        # Call super
        return super().cli(output=show_output, command=cmd)

# ===================================================================================================================================
# Parser for:
# * 'show flow monitor {name} cache sort {order} timestamp absolute {time} top {value} format table'
# * 'show flow monitor {name} cache sort timestamp absolute {time} top {value} format table'
# ===================================================================================================================================
class ShowFlowMonitorCacheSortOrderTimestamp(ShowFlowMonitorCacheSortOrderSuperParser, ShowFlowMonitorCacheSortOrderSchema):
    ''' Parser for:
            * 'show flow monitor {name} cache sort {order} timestamp absolute {time} top {value} format table',
            * 'show flow monitor {name} cache sort timestamp absolute {time} top {value} format table'

    '''

    cli_command = ['show flow monitor {name} cache sort {order} timestamp absolute {time} top {value} format table',
                    'show flow monitor {name} cache sort timestamp absolute {time} top {value} format table']

    def cli(self, name, time, value, order=None, output=None):
        if output is None:
            if order:
                cmd = self.cli_command[1].format(name=name, time=time, value=value, order=order)
            else:
                cmd = self.cli_command[0].format(name=name, time=time, value=value)
            show_output = self.device.execute(cmd)
        else:
            show_output = output
        
        # Call super
        return super().cli(output=show_output, command=cmd)
    
# ===================================================================================================================================
# Parser for:
# * 'show flow monitor {name} cache sort {order} transport tcp flags top {value} format table'
# * 'show flow monitor {name} cache sort {order} transport {port} top {value} format table'
# * 'show flow monitor {name} cache sort transport tcp flags top {value} format table'
# * 'show flow monitor {name} cache sort transport {port} top {value} format table'
# ===================================================================================================================================
class ShowFlowMonitorCacheSortOrderTransport(ShowFlowMonitorCacheSortOrderSuperParser, ShowFlowMonitorCacheSortOrderSchema):
    ''' Parser for:
            * 'show flow monitor {name} cache sort {order} transport tcp flags top {value} format table'
            * 'show flow monitor {name} cache sort {order} transport {port} top {value} format table'
            * 'show flow monitor {name} cache sort transport tcp flags top {value} format table'
            * 'show flow monitor {name} cache sort transport {port} top {value} format table'

    '''

    cli_command = ['show flow monitor {name} cache sort {order} transport tcp flags top {value} format table',
                    'show flow monitor {name} cache sort {order} transport {port} top {value} format table',
                    'show flow monitor {name} cache sort transport tcp flags top {value} format table',
                    'show flow monitor {name} cache sort transport {port} top {value} format table']

    def cli(self, name, value, order=None, port=None,output=None):
        if output is None:
            if order:
                if port:
                    cmd = self.cli_command[1].format(name=name, order=order, port=port, value=value)
                else:
                    cmd = self.cli_command[0].format(name=name, order=order, value=value)
            else:
                if port:
                    cmd = self.cli_command[3].format(name=name, port=port, value=value)
                else:
                    cmd = self.cli_command[2].format(name=name, value=value)
            show_output = self.device.execute(cmd)
        else:
            show_output = output
        
        # Call super
        return super().cli(output=show_output, command=cmd)

# ===================================================================================================================================
# Parser for:
# * 'show flow monitor {name} cache sort {order} datalink dot1q priority top {value} format table'
# * 'show flow monitor {name} cache sort {order} datalink dot1q vlan {direction} top {value} format table'
# * 'show flow monitor {name} cache sort {order} datalink ethertype top {value} format table'
# * 'show flow monitor {name} cache sort {order} datalink mac {destination} address {direction} top {value} format table'
# * 'show flow monitor {name} cache sort {order} datalink vlan {direction} top {value} format table'

# * 'show flow monitor {name} cache sort datalink dot1q priority top {value} format table'
# * 'show flow monitor {name} cache sort datalink dot1q vlan {direction} top {value} format table'
# * 'show flow monitor {name} cache sort datalink ethertype top {value} format table'
# * 'show flow monitor {name} cache sort datalink mac {destination} address {direction} top {value} format table'
# * 'show flow monitor {name} cache sort datalink vlan {direction} top {value} format table'
# ===================================================================================================================================
class ShowFlowMonitorCacheSortOrderDatalink(ShowFlowMonitorCacheSortOrderSuperParser, ShowFlowMonitorCacheSortOrderSchema):
    ''' Parser for:
            * 'show flow monitor {name} cache sort {order} datalink dot1q priority top {value} format table'
            * 'show flow monitor {name} cache sort {order} datalink dot1q vlan {direction} top {value} format table'
            * 'show flow monitor {name} cache sort {order} datalink ethertype top {value} format table'
            * 'show flow monitor {name} cache sort {order} datalink mac {destination} address {direction} top {value} format table'
            * 'show flow monitor {name} cache sort {order} datalink vlan {direction} top {value} format table'

            * 'show flow monitor {name} cache sort datalink dot1q priority top {value} format table'
            * 'show flow monitor {name} cache sort datalink dot1q vlan {direction} top {value} format table'
            * 'show flow monitor {name} cache sort datalink ethertype top {value} format table'
            * 'show flow monitor {name} cache sort datalink mac {destination} address {direction} top {value} format table'
            * 'show flow monitor {name} cache sort datalink vlan {direction} top {value} format table'

    '''

    cli_command = ['show flow monitor {name} cache sort {order} datalink {protocol} priority top {value} format table',
                    'show flow monitor {name} cache sort {order} datalink {protocol} vlan {direction} top {value} format table',
                    'show flow monitor {name} cache sort {order} datalink {protocol} top {value} format table',
                    'show flow monitor {name} cache sort {order} datalink {protocol} {destination} address {direction} top {value} format table',
                    'show flow monitor {name} cache sort {order} datalink {protocol} {direction} top {value} format table',

                    'show flow monitor {name} cache sort datalink {protocol} priority top {value} format table',
                    'show flow monitor {name} cache sort datalink {protocol} vlan {direction} top {value} format table',
                    'show flow monitor {name} cache sort datalink {protocol} top {value} format table',
                    'show flow monitor {name} cache sort datalink {protocol} {destination} address {direction} top {value} format table',
                    'show flow monitor {name} cache sort datalink {protocol} {direction} top {value} format table']

    def cli(self, name, protocol, value, direction=None, destination=None, order=None, output=None):
        if output is None:
            if order:
                if destination and direction:
                    cmd = self.cli_command[8].format(name=name, order=order, protocol=protocol, destination=destination, direction=direction, value=value)
                elif protocol=="dot1q":
                    if direction:
                        cmd = self.cli_command[6].format(name=name, order=order, protocol=protocol, direction=direction, value=value)
                    else:
                        cmd = self.cli_command[5].format(name=name, order=order, protocol=protocol, value=value)
                elif protocol=="vlan" and direction:
                    cmd = self.cli_command[9].format(name=name, order=order, protocol=protocol, direction=direction, value=value)
                else:
                    cmd = self.cli_command[7].format(name=name, order=order, protocol=protocol, value=value)
            else:
                if destination and direction:
                    cmd = self.cli_command[3].format(name=name, protocol=protocol, destination=destination, direction=direction, value=value)
                elif protocol=="dot1q":
                    if direction:
                        cmd = self.cli_command[1].format(name=name, protocol=protocol, direction=direction, value=value)
                    else:
                        cmd = self.cli_command[0].format(name=name, protocol=protocol, value=value)
                elif protocol=="vlan" and direction:
                    cmd = self.cli_command[4].format(name=name, protocol=protocol, direction=direction, value=value)
                else:
                    cmd = self.cli_command[2].format(name=name, protocol=protocol, value=value)
            show_output = self.device.execute(cmd)
        else:
            show_output = output
        
        # Call super
        return super().cli(output=show_output, command=cmd)

# ===================================================================================================================================
# Parser for:
# * 'show flow monitor {name} cache sort {order} ipv4 {destination} address top {value} format table'
# * 'show flow monitor {name} cache sort {order} ipv4 protocol top {value} format table'
# * 'show flow monitor {name} cache sort {order} ipv4 tos top {value} format table'
# * 'show flow monitor {name} cache sort {order} ipv4 ttl top {value} format table'
# * 'show flow monitor {name} cache sort {order} ipv4 version top {value} format table'

# * 'show flow monitor {name} cache sort ipv4 {destination} address top {value} format table'
# * 'show flow monitor {name} cache sort ipv4 protocol top {value} format table'
# * 'show flow monitor {name} cache sort ipv4 tos top {value} format table'
# * 'show flow monitor {name} cache sort ipv4 ttl top {value} format table'
# * 'show flow monitor {name} cache sort ipv4 version top {value} format table'
# ===================================================================================================================================
class ShowFlowMonitorCacheSortOrderIPv4(ShowFlowMonitorCacheSortOrderSuperParser, ShowFlowMonitorCacheSortOrderSchema):
    ''' Parser for:
            * 'show flow monitor {name} cache sort {order} ipv4 {destination} address top {value} format table',
            * 'show flow monitor {name} cache sort {order} ipv4 protocol top {value} format table',
            * 'show flow monitor {name} cache sort {order} ipv4 tos top {value} format table',
            * 'show flow monitor {name} cache sort {order} ipv4 ttl top {value} format table',
            * 'show flow monitor {name} cache sort {order} ipv4 version top {value} format table',

            * 'show flow monitor {name} cache sort ipv4 {destination} address top {value} format table',
            * 'show flow monitor {name} cache sort ipv4 protocol top {value} format table',
            * 'show flow monitor {name} cache sort ipv4 tos top {value} format table',
            * 'show flow monitor {name} cache sort ipv4 ttl top {value} format table',
            * 'show flow monitor {name} cache sort ipv4 version top {value} format table',

    '''

    cli_command = ['show flow monitor {name} cache sort {order} ipv4 {feature} address top {value} format table',
                    'show flow monitor {name} cache sort {order} ipv4 {feature} top {value} format table',
                    'show flow monitor {name} cache sort ipv4 {feature} address top {value} format table',
                    'show flow monitor {name} cache sort ipv4 {feature} top {value} format table']

    def cli(self, name, feature, value, order=None, output=None):
        if output is None:
            if order:
                if feature == "source" or feature =="destination":
                    cmd = self.cli_command[0].format(name=name, order=order, feature=feature, value=value)
                else:
                    cmd = self.cli_command[1].format(name=name, order=order, feature=feature, value=value)
            else:
                if feature == "source" or feature =="destination":
                    cmd = self.cli_command[2].format(name=name, feature=feature, value=value)
                else:
                    cmd = self.cli_command[3].format(name=name, feature=feature, value=value)
            show_output = self.device.execute(cmd)
        else:
            show_output = output
        
        # Call super
        return super().cli(output=show_output, command=cmd)

# ===================================================================================================================================
# Parser for:
# * 'show flow monitor {name} cache sort {order} ipv6 {destination} address top {value} format table'
# * 'show flow monitor {name} cache sort {order} ipv6 protocol top {value} format table'
# * 'show flow monitor {name} cache sort {order} ipv6 hop-limit top {value} format table'
# * 'show flow monitor {name} cache sort {order} ipv6 traffic-class top {value} format table'
# * 'show flow monitor {name} cache sort {order} ipv6 version top {value} format table'

# * 'show flow monitor {name} cache sort ipv6 {destination} address top {value} format table'
# * 'show flow monitor {name} cache sort ipv6 protocol top {value} format table'
# * 'show flow monitor {name} cache sort ipv6 hop-limit top {value} format table'
# * 'show flow monitor {name} cache sort ipv6 traffic-class top {value} format table'
# * 'show flow monitor {name} cache sort ipv6 version top {value} format table'
# ===================================================================================================================================
class ShowFlowMonitorCacheSortOrderIPv6(ShowFlowMonitorCacheSortOrderSuperParser, ShowFlowMonitorCacheSortOrderSchema):
    ''' Parser for:
            * 'show flow monitor {name} cache sort {order} ipv6 {destination} address top {value} format table'
            * 'show flow monitor {name} cache sort {order} ipv6 protocol top {value} format table'
            * 'show flow monitor {name} cache sort {order} ipv6 hop-limit top {value} format table'
            * 'show flow monitor {name} cache sort {order} ipv6 traffic-class top {value} format table'
            * 'show flow monitor {name} cache sort {order} ipv6 version top {value} format table'
    
            * 'show flow monitor {name} cache sort ipv6 {destination} address top {value} format table'
            * 'show flow monitor {name} cache sort ipv6 protocol top {value} format table'
            * 'show flow monitor {name} cache sort ipv6 hop-limit top {value} format table'
            * 'show flow monitor {name} cache sort ipv6 traffic-class top {value} format table'
            * 'show flow monitor {name} cache sort ipv6 version top {value} format table'

    '''

    cli_command = ['show flow monitor {name} cache sort {order} ipv6 {feature} address top {value} format table',
                    'show flow monitor {name} cache sort {order} ipv6 {feature} top {value} format table',
                    'show flow monitor {name} cache sort ipv6 {feature} address top {value} format table',
                    'show flow monitor {name} cache sort ipv6 {feature} top {value} format table']

    def cli(self, name, feature, value, order=None, output=None):
        if output is None:
            if order:
                if feature == "source" or feature =="destination":
                    cmd = self.cli_command[0].format(name=name, order=order, feature=feature, value=value)
                else:
                    cmd = self.cli_command[1].format(name=name, order=order, feature=feature, value=value)
            else:
                if feature == "source" or feature =="destination":
                    cmd = self.cli_command[0].format(name=name, feature=feature, value=value)
                else:
                    cmd = self.cli_command[1].format(name=name, feature=feature, value=value)
            show_output = self.device.execute(cmd)
        else:
            show_output = output
        
        # Call super
        return super().cli(output=show_output, command=cmd)

class ShowFlowExporterStatisticsSchema(MetaParser):
    """ Schema for:
            * show flow exporter statistics
            * show flow exporter {exporter} statistics
    """
    schema = {
        'flow_exporter': {
            Any(): {
                'pkt_send_stats': {
                    'last_cleared': str,
                    Optional(Any()): int
                },
                'client_send_stats': {
                    Any(): {
                        'records_added': {
                            'total': int,
                            Optional('sent'): int,
                            Optional('failed'): int
                        },
                        'bytes_added': {
                            'total': int,
                            Optional('sent'): int,
                            Optional('failed'): int
                        }
                    }
                }
            }
        }
    }


class ShowFlowExporterStatistics(ShowFlowExporterStatisticsSchema):
    """ Parser for:
            * show flow exporter statistics
            * show flow exporter {exporter} statistics
    """

    cli_command = ["show flow exporter statistics",
                   "show flow exporter {exporter} statistics"]

    def cli(self, exporter=None, output=None):

        if not output:
            if not exporter:
                output = self.device.execute(self.cli_command[0])
            else:
                output = self.device.execute(self.cli_command[1].format(exporter=exporter))

        # Flow Exporter test
        p1 = re.compile(r"^Flow +Exporter +(?P<exporter>\S+):$")

        # Packet send statistics (last cleared 00:10:10 ago):
        p2 = re.compile(r"^Packet +send +statistics +\(last +cleared +(?P<last_cleared>[\d:]+) +ago\):$")

        # Successfully sent:         10                     (1000 bytes)
        # No FIB:                    10                     (1000 bytes)
        # Adjacency failure:         10                     (1000 bytes)
        # Enqueued to process level: 10                     (1000 bytes)
        # Enqueueing failed:         10                     (1000 bytes)
        # IPC failed:                10                     (1000 bytes)
        # Output failed:             10                     (1000 bytes)
        # Fragmentation failed:      10                     (1000 bytes)
        # Encap fixup failed:        10                     (1000 bytes)
        # CEF not enabled:           10                     (1000 bytes)
        # Reason not given:          10                     (1000 bytes)
        # Rate limited:              10                     (1000 bytes)
        # No destination address:    10                     (1000 bytes)
        p3 = re.compile(r"^(?P<statistic>[\w\s]+): +(?P<pkts>\d+) +\((?P<bytes>\d+) +bytes\)$")

        # Client: client_name
        p4 = re.compile(r"^Client: +(?P<client>[\S\s]+)$")

        # Records added:             10
        p5 = re.compile(r"^Records +added: +(?P<total>\d+)$")

        # Bytes added:               10
        p6 = re.compile(r"^Bytes +added: +(?P<total>\d+)$")

        # - sent:                20
        p7 = re.compile(r"^- +sent: +(?P<sent>\d+)$")

        # - failed to send:      30
        p8 = re.compile(r"^- +failed +to +send: +(?P<failed>\d+)$")

        records_flag = False
        bytes_flag = False
        ret_dict = {}

        for line in output.splitlines():
            line = line.strip()

            # Flow Exporter test
            m = p1.match(line)
            if m:
                exporter_dict = ret_dict.setdefault('flow_exporter', {})\
                                        .setdefault(m.groupdict()['exporter'], {})
                continue

            # Packet send statistics (last cleared 00:10:10 ago):
            m = p2.match(line)
            if m:
                pkt_stats_dict = exporter_dict.setdefault('pkt_send_stats', {})
                pkt_stats_dict.update({'last_cleared': m.groupdict()['last_cleared']})
                continue

            # Successfully sent:         10                     (1000 bytes)
            # No FIB:                    10                     (1000 bytes)
            # Adjacency failure:         10                     (1000 bytes)
            # Enqueued to process level: 10                     (1000 bytes)
            # Enqueueing failed:         10                     (1000 bytes)
            # IPC failed:                10                     (1000 bytes)
            # Output failed:             10                     (1000 bytes)
            # Fragmentation failed:      10                     (1000 bytes)
            # Encap fixup failed:        10                     (1000 bytes)
            # CEF not enabled:           10                     (1000 bytes)
            # Reason not given:          10                     (1000 bytes)
            # Rate limited:              10                     (1000 bytes)
            # No destination address:    10                     (1000 bytes)
            m = p3.match(line)
            if m:
                key = re.sub(' ', '_', m.groupdict()['statistic']).lower()
                bytes_key = '{key}_bytes'.format(key=key)
                pkt_stats_dict.update({key: int(m.groupdict()['pkts'])})
                pkt_stats_dict.update({bytes_key: int(m.groupdict()['bytes'])})
                continue

            # Client: client_name
            m = p4.match(line)
            if m:
                client_dict = exporter_dict.setdefault('client_send_stats', {})\
                                           .setdefault(m.groupdict()['client'], {})
                continue

            # Records added:             10
            m = p5.match(line)
            if m:
                records_flag = True
                bytes_flag = False

                records_dict = client_dict.setdefault('records_added', {})
                records_dict.update({'total': int(m.groupdict()['total'])})
                continue

            # Bytes added:               10
            m = p6.match(line)
            if m:
                records_flag = False
                bytes_flag = True

                bytes_dict = client_dict.setdefault('bytes_added', {})
                bytes_dict.update({'total': int(m.groupdict()['total'])})
                continue

            # - sent:                20
            m = p7.match(line)
            if m:
                if records_flag:
                    records_dict.update({'sent': int(m.groupdict()['sent'])})
                elif bytes_flag:
                    bytes_dict.update({'sent': int(m.groupdict()['sent'])})
                continue

            # - failed to send:      30
            m = p8.match(line)
            if m:
                if records_flag:
                    records_dict.update({'failed': int(m.groupdict()['failed'])})
                elif bytes_flag:
                    bytes_dict.update({'failed': int(m.groupdict()['failed'])})

        return ret_dict


class ShowFlowMonitorSdwanFlowMonitorStatisticsSchema(MetaParser):
    ''' Schema for show flow monitor sdwan_flow_monitor statistics'''
    schema = {
        "cache_type": str,
        "cache_size": int,
        "current_entries": int,
        Optional("high_watermark"): int,
        "flows_added": int,
        "flows_aged":{
                    "total_flows_aged" : int,
                    Optional("active_timeout_secs"): int,
                    Optional("active_time"): int,
                    Optional("inactive_timeout_secs"):int,
                    Optional("inactive_time"):int
                }
            }


class ShowFlowMonitorSdwanFlowMonitorStatistics(ShowFlowMonitorSdwanFlowMonitorStatisticsSchema):

    """ Parser for "show flow monitor sdwan_flow_monitor statistics" """

    cli_command = "show flow monitor {flow_monitor_name} statistics"

    def cli(self,flow_monitor_name='',output=None):
        if output is None:
            out = self.device.execute(self.cli_command.format(flow_monitor_name=flow_monitor_name))
        else:
            out = output

        #Cache type: Normal (Platform cache)
        p1=re.compile(r'Cache+\s+type+\:+\s+(?P<cache_type>[\w\W\s()]+)')

        #Cache size: 200000
        p2=re.compile(r'Cache+\s+size+\:+\s+(?P<cache_size>\d+)')

        #Current entries: 12534
        p3=re.compile(r'Current+\s+entries+\:+\s+(?P<current_entries>\d+)')

        #High Watermark: 16030
        p4=re.compile(r'High+\s+Watermark+\:+\s+(?P<high_watermark>\d+)')

        #Flows added: 197808242
        p5=re.compile(r'Flows+\s+added+\:+\s+(?P<flows_added>\d+)')

        #Flows aged: 197795708
        p6=re.compile(r'Flows+\s+aged+\:+\s+(?P<flows_aged>\d+)')

        #- Active timeout ( 60 secs) 11897289
        p7=re.compile(r'\-+\s+Active+\s+timeout+\s+\(+\s+(?P<active_time_secs>\d+)+\s+secs+\)+\s+(?P<active_time>\d+)')

        #- Inactive timeout ( 10 secs) 185898419
        p8=re.compile(r'\-+\s+Inactive+\s+timeout+\s+\(+\s+(?P<inactive_time_secs>\d+)+\s+secs+\)+\s+(?P<inactive_time>\d+)')


        parsed_dict={}
        check_flag=0

        for line in out.splitlines():
            line = line.strip()
            m1= p1.match(line)
            if m1:
                #{'cache_type':'Normal (Platform cache)'}
                groups=m1.groupdict()
                parsed_dict['cache_type']=groups['cache_type']

            m2= p2.match(line)
            if m2:
                #{'cache_size':'200000'}
                groups=m2.groupdict()
                parsed_dict['cache_size']=int(groups['cache_size'])

            m3= p3.match(line)
            if m3:
                #{'current_entries':'12534'}
                groups=m3.groupdict()
                parsed_dict['current_entries']=int(groups['current_entries'])

            m4= p4.match(line)
            if m4:
                #{'high_watermark':'16030}
                groups=m4.groupdict()
                parsed_dict['high_watermark']=int(groups['high_watermark'])

            m5= p5.match(line)
            if m5:
                #{'flows_added':'197808242'}
                groups=m5.groupdict()
                parsed_dict['flows_added']=int(groups['flows_added'])

            m6= p6.match(line)
            if m6:
                #{'flows_aged':'1997795708'}
                parsed_dict['flows_aged']={}
                cur_dict=parsed_dict['flows_aged']
                groups=m6.groupdict()
                cur_dict['total_flows_aged']=int(groups['flows_aged'])

            m7=p7.match(line)
            if m7:
                #{'active_time_secs':'60','active_time':'11897289'}
                groups=m7.groupdict()
                cur_dict['active_timeout_secs']= int(groups['active_time_secs'])
                cur_dict['active_time']= int(groups['active_time'])

            m8=p8.match(line)
            if m8:
                #{'inactive_time_secs':'10','inactive_time':'185898419'}
                groups=m8.groupdict()
                cur_dict['inactive_timeout_secs']= int(groups['inactive_time_secs'])
                cur_dict['inactive_time']= int(groups['inactive_time'])

        return parsed_dict

# =================================================
# Schema for:
#   * 'show flow monitor all'
# ==================================================

class ShowFlowMonitorAllSchema(MetaParser):
    schema = {
        'flow_monitor_name': {
            Any(): {
                'description': str,
                'record_name': str,
                Optional('exporter_name'): str,
                'cache': {
                    'type': str,
                    'status': str,
                    'size': int,
                    'inactive_timeout': int,
                    'active_timeout': int,
                }
            },
        }
    }

# ===================================
# Parser for:
#   * 'show flow monitor all'
# ===================================

class ShowFlowMonitorAll(ShowFlowMonitorAllSchema):
    cli_command = 'show flow monitor all'

    def cli(self, output=None):
        if output is None:
            out = self.device.execute(self.cli_command)
        else:
            out = output

        ret_dict = {}

        # Flow Monitor v4_mon_sgt-output:
        p1 = re.compile(r'^Flow\sMonitor\s(?P<flow_monitor_name>[\w\-]+)\:$')

        # Description:       User defined
        p2 = re.compile(r'^Description:\s+(?P<description>[\w\s\.]+)$')

        # Flow Record:       v4-rec_sgt-output
        p3 = re.compile(r'^Flow\sRecord:\s+(?P<record_name>[\S\s]+)$')

        # Flow Exporter:     StealthWatch_Exporter
        p4 = re.compile(r'^Flow\sExporter:\s+(?P<exporter_name>\S+)$')

        # Cache
        p5 = re.compile(r'^(?P<cache>Cache)\:$')

        # Type:                 normal (Platform cache)
        p6 = re.compile(r'^Type:\s+(?P<type>.*)$')

        # Status:               not allocated
        p7 = re.compile(r'^Status:\s+(?P<status>[\w\s]+)$')

        # Size:                 10000 entries
        p8 = re.compile(r'^Size:\s+(?P<size>\d+)\sentries$')

        # Inactive Timeout:     15 secs
        p9 = re.compile(r'^Inactive\sTimeout:\s+(?P<inactive_timeout>\d+)\ssecs$')

        # Active Timeout:       60 secs
        p10 = re.compile(r'^Active\sTimeout:\s+(?P<active_timeout>\d+)\ssecs$')

        for line in out.splitlines():
            line = line.strip()

            # Flow Monitor v4_mon_sgt-output:
            m = p1.match(line)
            if m:
                group = m.groupdict()
                flow_monitor_name = group['flow_monitor_name']
                flow_dict = ret_dict.setdefault('flow_monitor_name', {}).setdefault(flow_monitor_name, {})
                continue

            # Description:       User defined
            m = p2.match(line)
            if m:
                group = m.groupdict()
                flow_dict['description'] = group['description']
                continue

            # Flow Record:       v4-rec_sgt-output
            m = p3.match(line)
            if m:
                group = m.groupdict()
                flow_dict['record_name'] = group['record_name']
                continue

            # Flow Exporter:     StealthWatch_Exporter
            m = p4.match(line)
            if m:
                group = m.groupdict()
                flow_dict['exporter_name'] = group['exporter_name']
                continue

            # Cache
            m = p5.match(line)
            if m:
                group = m.groupdict()
                cache_dict = flow_dict.setdefault('cache', {})
                continue

            # Type:                 normal (Platform cache)
            m = p6.match(line)
            if m:
                group = m.groupdict()
                cache_dict['type'] = group['type']
                continue

            # Status:               not allocated
            m = p7.match(line)
            if m:
                group = m.groupdict()
                cache_dict['status'] = group['status']
                continue

            # Size:                 10000 entries
            m = p8.match(line)
            if m:
                group = m.groupdict()
                cache_dict['size'] = int(group['size'])
                continue

            # Inactive Timeout:     15 secs
            m = p9.match(line)
            if m:
                group = m.groupdict()
                cache_dict['inactive_timeout'] = int(group['inactive_timeout'])
                continue

            # Active Timeout:       60 secs
            m = p10.match(line)
            if m:
                group = m.groupdict()
                cache_dict['active_timeout'] = int(group['active_timeout'])
                continue

        return ret_dict


class ShowFlowExporterSchema(MetaParser):
    schema = {
        'flow_exporter_name': {
            Any(): {
                'description': str,
                'export_protocol': str,
                'transport_config': {
                    'destination_type': str,
                    'destination_ip_address': str,
                    'source_ip_address': str,
                    'transport_protocol': str,
                    'destination_port': int,
                    'source_port': int,
                    'dscp': str,
                    'ttl': int,
                    'output_features': str,
                }
            }
        }
    }


class ShowFlowExporter(ShowFlowExporterSchema):
    cli_command = 'show flow exporter'

    def cli(self, output=None):
        if output is None:
            output = self.device.execute(self.cli_command)

        ret_dict = {}

        # Flow Exporter StealthWatch_Exporter:
        p1 = re.compile(r'^Flow\sExporter\s(?P<flow_exporter_name>\S+)\:$')

        # Description:              Export NetFlow to StealthWatch
        p2 = re.compile(r'^Description:\s+(?P<description>[\S\s]+)$')

        # Export protocol:          NetFlow Version 9
        p3 = re.compile(r'^Export\sprotocol:\s+(?P<export_protocol>[\S\s]+)$')

        # Transport Configuration:
        p4 = re.compile(r'^(?P<transport_config>(Transport Configuration:))$')

        # Destination type:       IP
        p5 = re.compile(r'^Destination\stype:\s+(?P<destination_type>\S+)$')

        # Destination IP address: 19.1.1.19
        p6 = re.compile(r'^Destination\sIP\saddress:\s+(?P<destination_ip_address>\S+)$')

        # Source IP address:      29.29.1.1
        p7 = re.compile(r'^Source\sIP\saddress:\s+(?P<source_ip_address>\S+)$')

        # Transport Protocol:     UDP
        p8 = re.compile(r'^Transport\sProtocol:\s+(?P<transport_protocol>\S+)$')

        # Destination Port:       2055
        p9 = re.compile(r'^Destination\sPort:\s+(?P<destination_port>\d+)$')

        # Source Port:            49165
        p10 = re.compile(r'^Source\sPort:\s+(?P<source_port>\d+)$')

        # DSCP:                   0x0
        p11 = re.compile(r'^DSCP:\s+(?P<dscp>\S+)$')

        # TTL:                    255
        p12 = re.compile(r'^TTL:\s+(?P<ttl>\d+)$')

        # Output Features:        Used
        p13 = re.compile(r'^Output\sFeatures:\s+(?P<output_features>\S+)$')

        for line in output.splitlines():
            line = line.strip()

            # Flow Exporter StealthWatch_Exporter:
            m = p1.match(line)
            if m:
                group = m.groupdict()
                if 'flow_exporter_name' not in ret_dict:
                    flow_exp_name = ret_dict.setdefault('flow_exporter_name', {})
                flow_exporter_name = group['flow_exporter_name']
                flow_dict = flow_exp_name.setdefault(flow_exporter_name, {})
                continue

            # Description:              Export NetFlow to StealthWatch
            m = p2.match(line)
            if m:
                group = m.groupdict()
                flow_dict['description'] = group['description']
                continue

            # Export protocol:          NetFlow Version 9
            m = p3.match(line)
            if m:
                group = m.groupdict()
                flow_dict['export_protocol'] = group['export_protocol']
                continue

            # Transport Configuration:
            m = p4.match(line)
            if m:
                group = m.groupdict()
                transport_config = flow_dict.setdefault('transport_config', {})
                continue

            # Destination type:       IP
            m = p5.match(line)
            if m:
                group = m.groupdict()
                transport_config['destination_type'] = group['destination_type']
                continue

            # Destination IP address: 19.1.1.19
            m = p6.match(line)
            if m:
                group = m.groupdict()
                transport_config['destination_ip_address'] = group['destination_ip_address']
                continue

            # Source IP address:      29.29.1.1
            m = p7.match(line)
            if m:
                group = m.groupdict()
                transport_config['source_ip_address'] = group['source_ip_address']
                continue

            # Transport Protocol:     UDP
            m = p8.match(line)
            if m:
                group = m.groupdict()
                transport_config['transport_protocol'] = group['transport_protocol']
                continue

            # Destination Port:       2055
            m = p9.match(line)
            if m:
                group = m.groupdict()
                transport_config['destination_port'] = int(group['destination_port'])
                continue

            # Source Port:            49165
            m = p10.match(line)
            if m:
                group = m.groupdict()
                transport_config['source_port'] = int(group['source_port'])
                continue

            # DSCP:                   0x0
            m = p11.match(line)
            if m:
                group = m.groupdict()
                transport_config['dscp'] = group['dscp']
                continue

            # TTL:                    255
            m = p12.match(line)
            if m:
                group = m.groupdict()
                transport_config['ttl'] = int(group['ttl'])
                continue

            # Output Features:        Used
            m = p13.match(line)
            if m:
                group = m.groupdict()
                transport_config['output_features'] = group['output_features']
                continue
        return ret_dict


class ShowFlowRecordSchema(MetaParser):
    schema = {
        'flow_record_name': {
            Any(): {
                'description': str,
                'no_of_users': int,
                'total_field_space': int,
                'fields': {
                    Optional('match_list'): ListOf(str),
                    Optional('collect_list'): ListOf(str),

                }
            }
        }
    }


class ShowFlowRecord(ShowFlowRecordSchema):

    cli_command= 'show flow record'

    def cli(self,output=None):
        if output is None:
            output = self.device.execute(self.cli_command)

        #flow record wireless avc basic:
        p1 = re.compile(r'^flow\srecord\s(?P<flow_record_name>.*):$')

        #Description:        Basic IPv4 Wireless AVC template
        p2 = re.compile(r'^Description:\s+(?P<description>.*)$')

        #No. of users:       0
        p3 = re.compile(r'^No\.\sof\susers\:\s+(?P<no_of_users>\d)$')

        #Total field space:  78 bytes
        p4 = re.compile(r'^Total\sfield\sspace\:\s+(?P<total_field_space>\d+)\sbytes$')

        #Fields:
        p5 = re.compile(r'^(?P<fields>Fields\:)$')

        #match ipv4 protocol
        #match ipv4 source address
        #match ipv4 destination address
        #match transport source-port
        #match transport destination-port
        p6 = re.compile(r'^match\s(?P<match_list>.*)$')

        #collect counter bytes long
        #collect counter packets long
        #collect wireless ap mac address
        #collect wireless client mac address
        p7 = re.compile(r'^collect\s(?P<collect_list>.*)$')

        ret_dict = {}
        match_filed_list = []
        collect_field_list = []

        for line in output.splitlines():
            line = line.strip()

            #flow record wireless avc basic:
            m = p1.match(line)
            if m:
                group = m.groupdict()
                flow_record_name = group['flow_record_name']
                flow_dict = ret_dict.setdefault('flow_record_name', {}).setdefault(flow_record_name, {})
                continue

            ##Description:        Basic IPv4 Wireless AVC template
            m = p2.match(line)
            if m:
                group = m.groupdict()
                flow_dict['description'] = group['description']
                continue

            ##No. of users:       0
            m = p3.match(line)
            if m:
                group = m.groupdict()
                flow_dict['no_of_users'] = int(group['no_of_users'])
                continue

            #Total field space:  49 bytes
            m = p4.match(line)
            if m:
                group = m.groupdict()
                flow_dict['total_field_space'] = int(group['total_field_space'])
                continue

            ##Fields:
            m = p5.match(line)
            if m:
                group = m.groupdict()
                fields_dict = flow_dict.setdefault('fields', {})
                continue

            #match ipv4 protocol
            #match ipv4 source address
            #match ipv4 destination address
            #match transport source-port
            #match transport destination-port
            m = p6.match(line)
            if m:
                group = m.groupdict()
                match_filed = group['match_list']
                match_filed_list = fields_dict.setdefault('match_list', [])
                match_filed_list.append(match_filed)
                continue

            #collect counter bytes long
            #collect counter packets long
            #collect wireless ap mac address
            #collect wireless client mac address
            m = p7.match(line)
            if m:
                group = m.groupdict()
                collect_field = group['collect_list']
                collect_field_list = fields_dict.setdefault('collect_list', [])
                collect_field_list.append(collect_field)
                continue

        return ret_dict


# ===========================================
# Schema for 'show flow record {record_name}'
# ===========================================
class ShowFlowRecordNameSchema(MetaParser):
    """Schema for 'show flow record {record_name}'"""

    schema = {
        'flow_record_name': {
            Any(): {
                'description': str,
                'no_of_users': int,
                'total_field_space': int,
                'fields': {
                    Optional('match_list'): ListOf(str),
                    Optional('collect_list'): ListOf(str),
                }
            }
        }
    }


# ===========================================
# Parser for 'show flow record {record_name}'
# ===========================================
class ShowFlowRecordName(ShowFlowRecordNameSchema):
    """Parser for 'show flow record {record_name}'"""

    cli_command = 'show flow record {record_name}'

    def cli(self, record_name='', output=None):
        if output is None:
            output = self.device.execute(self.cli_command.format(record_name=record_name))

        # flow record mpls-bt:
        p1 = re.compile(r'^flow\s+record\s+(?P<flow_record_name>.+):$')

        # Description:        User defined
        p2 = re.compile(r'^Description:\s+(?P<description>.+)$')

        # No. of users:       1
        p3 = re.compile(r'^No\.\s+of\s+users:\s+(?P<no_of_users>\d+)$')

        # Total field space:  85 bytes
        p4 = re.compile(r'^Total\s+field\s+space:\s+(?P<total_field_space>\d+)\s+bytes$')

        # Fields:
        p5 = re.compile(r'^Fields:$')

        # match ipv4 ttl
        # match mpls label 1 ttl
        # match routing pw destination address
        p6 = re.compile(r'^match\s+(?P<match_list>.+)$')

        # collect ipv6 version
        # collect counter bytes
        # collect timestamp sys-uptime first
        p7 = re.compile(r'^collect\s+(?P<collect_list>.+)$')

        ret_dict = {}
        flow_dict = {}
        fields_dict = {}

        for line in output.splitlines():
            line = line.strip()

            # flow record mpls-bt:
            m = p1.match(line)
            if m:
                group = m.groupdict()
                flow_record_name = group['flow_record_name']
                flow_dict = ret_dict.setdefault('flow_record_name', {}).setdefault(flow_record_name, {})
                continue

            # Description:        User defined
            m = p2.match(line)
            if m:
                group = m.groupdict()
                flow_dict['description'] = group['description']
                continue

            # No. of users:       1
            m = p3.match(line)
            if m:
                group = m.groupdict()
                flow_dict['no_of_users'] = int(group['no_of_users'])
                continue

            # Total field space:  85 bytes
            m = p4.match(line)
            if m:
                group = m.groupdict()
                flow_dict['total_field_space'] = int(group['total_field_space'])
                continue

            # Fields:
            m = p5.match(line)
            if m:
                fields_dict = flow_dict.setdefault('fields', {})
                continue

            # match ipv4 ttl
            m = p6.match(line)
            if m:
                group = m.groupdict()
                match_field_list = fields_dict.setdefault('match_list', [])
                match_field_list.append(group['match_list'])
                continue

            # collect ipv6 version
            m = p7.match(line)
            if m:
                group = m.groupdict()
                collect_field_list = fields_dict.setdefault('collect_list', [])
                collect_field_list.append(group['collect_list'])
                continue

        return ret_dict


class ShowRunningConfigFlowExporterSchema(MetaParser):
    schema = {
        'flow_exporter_name': {
            Any(): {
                Optional('description'): str,
                Optional('destination'): str,
                Optional('source'): str,
                Optional('dscp'): int,
                Optional('ttl'): int,
                Optional('transport_protocol'): str,
                Optional('transport_protocol_port'): int,
                Optional('export_protocol'): str,
                Optional('options'): ListOf(str),
                Optional('match_counter_packets_long_gt'): int
            }
        }
    }


class ShowRunningConfigFlowExporter(ShowRunningConfigFlowExporterSchema):

    cli_command = 'show running-config flow exporter'

    def cli(self, output=None):
        if output is None:
            output = self.device.execute(self.cli_command)

        #flow exporter export_prime1_nf10
        p1 = re.compile(r'flow\s+exporter\s+(?P<flow_exporter_name>.*)$')

        #description test_expoter
        p2 = re.compile(r'description\s+(?P<description>.*)$')

        #destination 10.5.28.112
        p3 = re.compile(r'destination\s+(?P<destination>\S+)$')

        #source Loopback0
        p4 = re.compile(r'source\s+(?P<source>.*)$')

        #dscp 5
        p5 = re.compile(r'dscp\s+(?P<dscp>\d+)$')

        #ttl 64
        p6 = re.compile(r'ttl\s+(?P<ttl>\d+)$')

        #transport udp 555
        p7 = re.compile(r'transport\s+(?P<transport_protocol>\S+)\s+(?P<transport_protocol_port>\d+)$')

        #export-protocol ipfix
        p8 = re.compile(r'export-protocol\s+(?P<export_protocol>\S+)$')

        #option interface-table timeout 10
        #option vrf-table timeout 10
        #option sampler-table
        #option application-table timeout 10
        #option application-attributes timeout 10
        p9 = re.compile(r'option\s+(?P<options>.*)$')

        #match counter packets long gt 128
        p10 = re.compile(r'match\s+counter\s+packets\s+long\s+gt\s+(?P<match_counter_packets_long_gt>\d+)$')

        ret_dict = {}

        for line in output.splitlines():
            line = line.strip()

            #flow exporter export_prime1_nf10
            m = p1.match(line)
            if m:
                group = m.groupdict()
                flow_exporter_name = group['flow_exporter_name']
                flow_dict = ret_dict.setdefault('flow_exporter_name', {}).setdefault(flow_exporter_name, {})
                continue

            #description test_expoter
            m = p2.match(line)
            if m:
                group = m.groupdict()
                flow_dict['description'] = group['description']
                continue

            #destination 10.5.28.112
            m = p3.match(line)
            if m:
                group = m.groupdict()
                flow_dict['destination'] = group['destination']
                continue

            #source Loopback0
            m = p4.match(line)
            if m:
                group = m.groupdict()
                flow_dict['source'] = group['source']
                continue

            #dscp 5
            m = p5.match(line)
            if m:
                group = m.groupdict()
                flow_dict['dscp'] = int(group['dscp'])
                continue

            #ttl 64
            m = p6.match(line)
            if m:
                group = m.groupdict()
                flow_dict['ttl'] = int(group['ttl'])
                continue

            #transport udp 555
            m = p7.match(line)
            if m:
                group = m.groupdict()
                flow_dict['transport_protocol'] = group['transport_protocol']
                flow_dict['transport_protocol_port'] = int(group['transport_protocol_port'])
                continue

            #export-protocol ipfix
            m = p8.match(line)
            if m:
                group = m.groupdict()
                flow_dict['export_protocol'] = group['export_protocol']
                continue

            #option interface-table timeout 10
            #option vrf-table timeout 10
            #option sampler-table
            m = p9.match(line)
            if m:
                group = m.groupdict()
                option = group['options']
                flow_dict.setdefault('options', []).append(option)
                continue

            #match counter packets long gt 128
            m = p10.match(line)
            if m:
                group = m.groupdict()
                flow_dict['match_counter_packets_long_gt'] = int(group['match_counter_packets_long_gt'])
                continue

        return ret_dict


class ShowRunningConfigFlowRecordSchema(MetaParser):
    schema = {
        'flow_record': {
            Any(): {
                Optional('match_list'): ListOf(str),
                Optional('collect_list'): ListOf(str),
            }
        }
    }

class ShowRunningConfigFlowRecord(ShowRunningConfigFlowRecordSchema):

    cli_command = 'show running-config flow record'

    def cli(self, output=None):
        if output is None:
            output = self.device.execute(self.cli_command)

        # flow record record_l2_in
        p1 = re.compile(r'^flow\srecord\s(?P<flow_record>.*)$')

        # match datalink ethertype
        # match datalink vlan input
        # match datalink mac source address input
        # match datalink mac destination address input
        p2 = re.compile(r'^match\s(?P<match_list>.*)$')

        # collect counter bytes long
        # collect counter packets long
        # collect timestamp absolute first
        p3 = re.compile(r'^collect\s(?P<collect_list>.*)$')

        ret_dict = {}

        for line in output.splitlines():

            line = line.strip()

            # flow record record_l2_in
            m = p1.match(line)

            if m:
                group = m.groupdict()
                flow_record_name = group['flow_record']
                flow_dict = ret_dict.setdefault('flow_record', {}).setdefault(flow_record_name, {})
                continue

            # match datalink ethertype
            # match datalink vlan input
            # match datalink mac source address input
            # match datalink mac destination address input
            m = p2.match(line)

            if m:
                group = m.groupdict()
                match_list = group['match_list']
                match_filed_list = flow_dict.setdefault('match_list', [])
                match_filed_list.append(match_list)
                continue

            # collect counter bytes long
            # collect counter packets long
            # collect timestamp absolute first
            m = p3.match(line)

            if m:
                group = m.groupdict()
                collect_list = group['collect_list']
                collect_field_list = flow_dict.setdefault('collect_list', [])
                collect_field_list.append(collect_list)
                continue

        return ret_dict

# =================================================
# Schema for:
#   * 'show flow monitor Check'
# ==================================================

class ShowFlowMonitorCheckSchema(MetaParser):
    schema = {
        'flow_monitor_name': {
            Any(): {
                'description': str,
                'record_name': str,
                Optional('exporter_name'): str,
                'cache': {
                    'type': str,
                    'status': str,
                    'size': int,
                    'inactive_timeout': int,
                    'active_timeout': int,
                }
            },
        }
    }

# ===================================
# Parser for:
#   * 'show flow monitor check'
# ===================================

class ShowFlowMonitorCheck(ShowFlowMonitorCheckSchema):
    cli_command = 'show flow monitor'

    def cli(self, output=None):
        if output is None:
            out = self.device.execute(self.cli_command)
        else:
            out = output

        ret_dict = {}

        # Flow Monitor v4_mon_sgt-output:
        p1 = re.compile(r'^Flow\sMonitor\s(?P<flow_monitor_name>[\w\-]+)\:$')

        # Description:       User defined
        p2 = re.compile(r'^Description:\s+(?P<description>[\w\s\.]+)$')

        # Flow Record:       v4-rec_sgt-output
        p3 = re.compile(r'^Flow\sRecord:\s+(?P<record_name>[\S\s]+)$')

        # Flow Exporter:     StealthWatch_Exporter
        p4 = re.compile(r'^Flow\sExporter:\s+(?P<exporter_name>\S+)$')

        # Cache
        p5 = re.compile(r'^(?P<cache>Cache)\:$')

        # Type:                 normal (Platform cache)
        p6 = re.compile(r'^Type:\s+(?P<type>.*)$')

        # Status:               not allocated
        p7 = re.compile(r'^Status:\s+(?P<status>[\w\s]+)$')

        # Size:                 10000 entries
        p8 = re.compile(r'^Size:\s+(?P<size>\d+)\sentries$')

        # Inactive Timeout:     15 secs
        p9 = re.compile(r'^Inactive\sTimeout:\s+(?P<inactive_timeout>\d+)\ssecs$')

        # Active Timeout:       60 secs
        p10 = re.compile(r'^Active\sTimeout:\s+(?P<active_timeout>\d+)\ssecs$')

        for line in out.splitlines():
            line = line.strip()

            # Flow Monitor v4_mon_sgt-output:
            m = p1.match(line)
            if m:
                group = m.groupdict()
                flow_monitor_name = group['flow_monitor_name']
                flow_dict = ret_dict.setdefault('flow_monitor_name', {}).setdefault(flow_monitor_name, {})
                continue

            # Description:       User defined
            m = p2.match(line)
            if m:
                group = m.groupdict()
                flow_dict['description'] = group['description']
                continue

            # Flow Record:       v4-rec_sgt-output
            m = p3.match(line)
            if m:
                group = m.groupdict()
                flow_dict['record_name'] = group['record_name']
                continue

            # Flow Exporter:     StealthWatch_Exporter
            m = p4.match(line)
            if m:
                group = m.groupdict()
                flow_dict['exporter_name'] = group['exporter_name']
                continue

            # Cache
            m = p5.match(line)
            if m:
                group = m.groupdict()
                cache_dict = flow_dict.setdefault('cache', {})
                continue

            # Type:                 normal (Platform cache)
            m = p6.match(line)
            if m:
                group = m.groupdict()
                cache_dict['type'] = group['type']
                continue

            # Status:               not allocated
            m = p7.match(line)
            if m:
                group = m.groupdict()
                cache_dict['status'] = group['status']
                continue

            # Size:                 10000 entries
            m = p8.match(line)
            if m:
                group = m.groupdict()
                cache_dict['size'] = int(group['size'])
                continue

            # Inactive Timeout:     15 secs
            m = p9.match(line)
            if m:
                group = m.groupdict()
                cache_dict['inactive_timeout'] = int(group['inactive_timeout'])
                continue

            # Active Timeout:       60 secs
            m = p10.match(line)
            if m:
                group = m.groupdict()
                cache_dict['active_timeout'] = int(group['active_timeout'])
                continue

        return ret_dict

# =================================================================================================================================
# Schema for 'show flow monitor {name} cache filter {int_type} {direction} {interface_name} sort highest {int_type} {direction} {top}'
# =================================================================================================================================
class ShowFlowMonitorCacheFilterInterfaceSchema(MetaParser):
    ''' Schema for "show flow monitor {name} cache filter {int_type} {direction} {interface_name} sort highest {int_type} {direction} {top}" '''

    schema = {
        "processed_flow": int,
        "matched_flow": int,
        "aggregated_flow": int,
        "showing_flow": str,
        Optional("ipv4_source_address"): ListOf(str),
        Optional("ipv4_dest_address"): ListOf(str),
        Optional("trans_source_port"): ListOf(str),
        Optional("trans_dest_port"): ListOf(str),
        Optional("interface_output"): ListOf(str),
        Optional("interface_input_val") : ListOf(str),
        "ip_version": ListOf(str),
        "ip_protocol": ListOf(str),
        Optional("ip_ttl"): ListOf(str),
        Optional("interface_input"): ListOf(str),
        Optional("interface_output_val"): ListOf(str),
        "counter_packets_long": ListOf(str),
        "timestamp_abs_first": ListOf(str),
        "timestamp_abs_last": ListOf(str),
        "counter_bytes_layers_long": ListOf(str),
        Optional("ip_tos"): ListOf(str),
        Optional("ipv6_source_address"): ListOf(str),
        Optional("ipv6_dest_address"): ListOf(str)
    }

# ===================================================================================================================================
# Parser for 'show flow monitor {name} cache filter {int_type} {direction} {interface_name} sort highest {int_type} {direction} {top}'
# ===================================================================================================================================
class ShowFlowMonitorCacheFilterInterface(ShowFlowMonitorCacheFilterInterfaceSchema):
    ''' Parser for
      "show flow monitor {name} cache filter {int_type} {direction} {interface_name} sort highest {int_type} {direction} {top}"
    '''

    cli_command = 'show flow monitor {name} cache filter {int_type} {direction} {interface_name} sort highest {other_int_type} {other_direction} {top}'

    def cli(self, name, int_type, direction, interface_name, top, output=None):
        if output is None:
            cmd = self.cli_command.format(name=name, int_type=int_type, direction=direction, interface_name=interface_name, other_int_type=int_type, other_direction=direction, top=top)
            output = self.device.execute(cmd)
            out = output
        else:
            out = output

        # Init vars
        ret_dict = {}

        # Processed 1032 flows
        p1 = re.compile(r'^Processed (?P<processed_flow>[\d]+) flows$')

        # Matched 479 flows
        p2 = re.compile(r'^Matched (?P<matched_flow>[\d]+) flows$')

        # Aggregated to 479 flows
        p3 = re.compile(r'^Aggregated to (?P<aggregated_flow>[\d]+) flows$')

        # Showing the top 2 flows
        p4 = re.compile(r'^Showing the (?P<showing_flow>[\w\ ]+) flows$')

        # IPV4 SOURCE ADDRESS:        11.11.19.1
        p5 = re.compile(r'^IPV4 SOURCE ADDRESS:        (?P<ipv4_source_address>[\w\.]+)$')

        # IPV4 DESTINATION ADDRESS:   224.0.0.6
        p6 = re.compile(r'^IPV4 DESTINATION ADDRESS:   (?P<ipv4_dest_address>[\w\.]+)$')

        # INTERFACE OUTPUT:           Gi1/0/13
        p7 = re.compile(r'^INTERFACE OUTPUT:           (?P<interface_output>[\w\/]+)$')

        # IP VERSION:                 4
        p8 = re.compile(r'^IP VERSION:                 (?P<ip_version>[\d]+)$')

        # IP PROTOCOL:                89
        p9 = re.compile(r'^IP PROTOCOL:                (?P<ip_protocol>[\d]+)$')

        # IP TTL:                     1
        p10 = re.compile(r'^IP TTL:                     (?P<ip_ttl>[\d]+)$')

        # interface input:            Null
        p11 = re.compile(r'^interface input:            (?P<interface_input>[\w\/]+)$')

        # counter packets long:       3
        p12 = re.compile(r'^counter packets long:       (?P<counter_packets_long>[\d]+)$')

        # timestamp abs first:        17:36:52.000
        p13 = re.compile(r'^timestamp abs first:        (?P<timestamp_abs_first>[\d\:\.]+)$')

        # timestamp abs last:         17:36:53.000
        p14 = re.compile(r'^timestamp abs last:         (?P<timestamp_abs_last>[\d\:\.]+)$')

        # counter bytes layer2 long:  2550
        p15 = re.compile(r'^counter bytes layer2 long:  (?P<counter_bytes_layers_long>[\d]+)$')

        # TRNS SOURCE PORT:           0
        p16 = re.compile(r'^TRNS SOURCE PORT:           (?P<trans_source_port>[\d]+)$')

        # TRNS DESTINATION PORT:      0
        p17 = re.compile(r'^TRNS DESTINATION PORT:      (?P<trans_dest_port>[\d]+)$')

        # INTERFACE INPUT:            Gi1/0/13
        p18 = re.compile(r'^INTERFACE INPUT:            (?P<interface_input_val>[\w\/]+)$')

        # interface output:           Null
        p19 = re.compile(r'^interface output:           (?P<interface_output_val>[\w\/]+)$')

        # IP TOS:                     0x00
        p20 = re.compile(r'^IP TOS:                     (?P<ip_tos>[\w\/]+)$')

        # IPV6 SOURCE ADDRESS:        4100:1:7:33::1
        p21 = re.compile(r'^IPV6 SOURCE ADDRESS:        (?P<ipv6_source_address>[\w\:]+)$')

        # IPV6 DESTINATION ADDRESS:   21:28:1::2
        p22 = re.compile(r'^IPV6 DESTINATION ADDRESS:   (?P<ipv6_dest_address>[\w\:]+)$')

        for line in out.splitlines():
            line = line.strip()

            # Processed 1032 flows
            m = p1.match(line)
            if m:
                group = m.groupdict()
                ret_dict.update({'processed_flow': int(group['processed_flow'])})
                continue

            # Matched 479 flows
            m = p2.match(line)
            if m:
                group = m.groupdict()
                ret_dict.update({'matched_flow': int(group['matched_flow'])})
                continue

            # Aggregated to 479 flows
            m = p3.match(line)
            if m:
                group = m.groupdict()
                ret_dict.update({'aggregated_flow': int(group['aggregated_flow'])})
                continue

            # Showing the top 2 flows
            m = p4.match(line)
            if m:
                group = m.groupdict()
                ret_dict.update({'showing_flow': group['showing_flow']})
                continue

            # IPV4 SOURCE ADDRESS:        11.11.19.1
            m = p5.match(line)
            if m:
                group = m.groupdict()
                ipv4_source_addr_dict = ret_dict.setdefault('ipv4_source_address', [])
                ipv4_source_addr_dict.append(group['ipv4_source_address'])
                continue

            # IPV4 DESTINATION ADDRESS:   224.0.0.6
            m = p6.match(line)
            if m:
                group = m.groupdict()
                ipv4_dest_address = ret_dict.setdefault('ipv4_dest_address', [])
                ipv4_dest_address.append(group['ipv4_dest_address'])
                continue

            # INTERFACE OUTPUT:           Gi1/0/13
            m = p7.match(line)
            if m:
                group = m.groupdict()
                interface_output = ret_dict.setdefault('interface_output', [])
                interface_output.append(group['interface_output'])
                continue
            
            # IP VERSION:                 4
            m = p8.match(line)
            if m:
                group = m.groupdict()
                ip_version = ret_dict.setdefault('ip_version', [])
                ip_version.append(group['ip_version'])
                continue
            
            # IP PROTOCOL:                89
            m = p9.match(line)
            if m:
                group = m.groupdict()
                ip_protocol = ret_dict.setdefault('ip_protocol', [])
                ip_protocol.append(group['ip_protocol'])
                continue
            
            # IP TTL:                     1
            m = p10.match(line)
            if m:
                group = m.groupdict()
                ip_ttl = ret_dict.setdefault('ip_ttl', [])
                ip_ttl.append(group['ip_ttl'])
                continue
            
            # interface input:            Null
            m = p11.match(line)
            if m:
                group = m.groupdict()
                interface_input = ret_dict.setdefault('interface_input', [])
                interface_input.append(group['interface_input'])
                continue
            
            # counter packets long:       3
            m = p12.match(line)
            if m:
                group = m.groupdict()
                counter_packets_long = ret_dict.setdefault('counter_packets_long', [])
                counter_packets_long.append(group['counter_packets_long'])
                continue
            
            # timestamp abs first:        17:36:52.000
            m = p13.match(line)
            if m:
                group = m.groupdict()
                timestamp_abs_first = ret_dict.setdefault('timestamp_abs_first', [])
                timestamp_abs_first.append(group['timestamp_abs_first'])
                continue
            
            # timestamp abs last:         17:36:53.000
            m = p14.match(line)
            if m:
                group = m.groupdict()
                timestamp_abs_last = ret_dict.setdefault('timestamp_abs_last', [])
                timestamp_abs_last.append(group['timestamp_abs_last'])
                continue

            # counter bytes layer2 long:  2550
            m = p15.match(line)
            if m:
                group = m.groupdict()
                counter_bytes_layers_long = ret_dict.setdefault('counter_bytes_layers_long', [])
                counter_bytes_layers_long.append(group['counter_bytes_layers_long'])
                continue
            
            # TRNS SOURCE PORT:           0
            m = p16.match(line)
            if m:
                group = m.groupdict()
                trans_source_port = ret_dict.setdefault('trans_source_port', [])
                trans_source_port.append(group['trans_source_port'])
                continue
            
            # TRNS DESTINATION PORT:      0
            m = p17.match(line)
            if m:
                group = m.groupdict()
                trans_dest_port = ret_dict.setdefault('trans_dest_port', [])
                trans_dest_port.append(group['trans_dest_port'])
                continue
            
            # INTERFACE INPUT:            Gi1/0/13
            m = p18.match(line)
            if m:
                group = m.groupdict()
                interface_input_val = ret_dict.setdefault('interface_input_val', [])
                interface_input_val.append(group['interface_input_val'])
                continue
            
            # interface output:           Null
            m = p19.match(line)
            if m:
                group = m.groupdict()
                interface_output_val = ret_dict.setdefault('interface_output_val', [])
                interface_output_val.append(group['interface_output_val'])
                continue

            # IP TOS:                     0x00
            m = p20.match(line)
            if m:
                group = m.groupdict()
                ip_tos = ret_dict.setdefault('ip_tos', [])
                ip_tos.append(group['ip_tos'])
                continue
            
            # IPV6 SOURCE ADDRESS:        4100:1:7:33::1
            m = p21.match(line)
            if m:
                group = m.groupdict()
                ipv6_source_address = ret_dict.setdefault('ipv6_source_address', [])
                ipv6_source_address.append(group['ipv6_source_address'])
                continue
            
            # IPV6 DESTINATION ADDRESS:   21:28:1::2
            m = p22.match(line)
            if m:
                group = m.groupdict()
                ipv6_dest_address = ret_dict.setdefault('ipv6_dest_address', [])
                ipv6_dest_address.append(group['ipv6_dest_address'])
                continue
            
        return ret_dict

# ====================================================================================================================================
# Schema for 'show flow monitor {name} cache filter interface {direction} {interface_name} ipv4 {address_direction} address {address}'
# ====================================================================================================================================
class ShowFlowMonitorCacheFilterInterfaceIPv4Schema(MetaParser):
    ''' Schema for "show flow monitor {name} cache filter interface {direction} {interface_name} ipv4 {address_direction} address {address}" '''

    schema = {
    	'cache_type': str,
    	'cache_size': str,
    	'current_entries':str,
    	'high_watermark': str,
    	'flows_added': str,
    	'flows_not_added': str,
    	'flows_aged': str,
    	'flows' : {
    		Any() : { # index
				'ipv4_source_address': str,
				'ipv4_destination_address': str,
				'source_port': str,
				'destination_port': str,
				'vpn_id': str,
				'ip_protocol': str,
				'tcp_flags': str,
				'interface_input': str,
				'interface_output': str,
				'counter_bytes_long': str,
				'counter_packets_long': str,
				'timestamp_abs_first': str,
				'timestamp_abs_last': str,
				'flow_end_reason': str,
				'connection_initiator': str,
				'interface_overlay_session_id_input': str,
				'interface_overlay_session_id_output': str,
				'connection_connection_id_long': str,
				'drop_cause_id': str,
				'counter_bytes_drop_long': str,
				'sdwan_sla_not_met': str,
				'sdwan_preferred_color_not_met': str,
				'sdwan_queue_id': str,
				'counter_packets_drop_long': str,
				'ip_tos': str,
				'ip_dscp': str,
				'ip_dscp_output': str,
				'application_name': str,
			}
    	}
	}

# ====================================================================================================================================
# Parser for 'show flow monitor {name} cache filter interface {direction} {interface_name} ipv4 {address_direction} address {address}'
# ====================================================================================================================================
class ShowFlowMonitorCacheFilterInterfaceIPv4(ShowFlowMonitorCacheFilterInterfaceIPv4Schema):
    ''' Parser for
      "show flow monitor {name} cache filter interface {direction} {interface_name} ipv4 {address_direction} address {address}"
    '''

    cli_command = 'show flow monitor {name} cache filter interface {direction} {interface_name} ipv4 {address_direction} address {address}'

    def cli(self, name='', direction='', interface_name='', address_direction='', address='', output=None):
        if output is None:
            cmd = self.cli_command.format(name=name, direction=direction, interface_name=interface_name, address_direction=address_direction, address=address)
            output = self.device.execute(cmd)
            out = output
        else:
            out = output

        # Init vars
        ret_dict = {}
        index = 0

        #  Cache type:                               Normal (Platform cache)
        p1_1 = re.compile(r'^\s*Cache\s+type:\s+(?P<cache_type>.*)$')

        #  Cache size:                              1000000
        p1_2 = re.compile(r'^\s*Cache\s+size:\s+(?P<cache_size>\d+)$')
        
        #  Current entries:                               5
        p1_3 = re.compile(r'^\s*Current\s+entries:\s+(?P<current_entries>\d+)$')

        #  High Watermark:                          1003094
        p1_4 = re.compile(r'^\s*High\s+Watermark:\s+(?P<high_watermark>\d+)$')

        #  Flows added:                          2470340673
        p1_5 = re.compile(r'^\s*Flows\s+added:\s+(?P<flows_added>\d+)$')

        #  Flows not added:                      26936258373
        p1_6 = re.compile(r'^\s*Flows\s+not\s+added:\s+(?P<flows_not_added>\d+)$')

        #  Flows aged:                           2470340668
        p1_7 = re.compile(r'^\s*Flows\s+aged:\s+(?P<flows_aged>\d+)$')

        #IPV4 SOURCE ADDRESS:                  121.0.5.2
        p2_1 = re.compile(r'^\s*IPV4\s+SOURCE\s+ADDRESS\s*:\s+(?P<ipv4_source_address>[\d\.]+)$')

        #IPV4 DESTINATION ADDRESS:             106.0.5.2
        p2_2 = re.compile(r'^\s*IPV4\s+DESTINATION\s+ADDRESS\s*:\s+(?P<ipv4_destination_address>[\d\.]+)$')

        #TRNS SOURCE PORT:                     1025
        p2_3 = re.compile(r'^\s*TRNS\s+SOURCE\s+PORT\s*:\s+(?P<source_port>\d+)$')

        #TRNS DESTINATION PORT:                63
        p2_4 = re.compile(r'^\s*TRNS\s+DESTINATION\s+PORT\s*:\s+(?P<destination_port>\d+)$')

        #IP VPN ID:                            5
        p2_5 = re.compile(r'^\s*IP\s+VPN\s+ID\s*:\s+(?P<vpn_id>\d+)$')

        #IP PROTOCOL:                          17
        p2_6 = re.compile(r'^\s*IP\s+PROTOCOL\s*:\s+(?P<ip_protocol>\d+)$')

        #tcp flags:                            0x18
        p2_7 = re.compile(r'^\s*tcp\s+flags\s*:\s+(?P<tcp_flags>.*)$')

        #interface input:                      Hu0/1/2.5
        p2_8 = re.compile(r'^\s*interface\s+input\s*:\s+(?P<interface_input>.*)$')

        #interface output:                     Hu0/1/0.3
        p2_9 = re.compile(r'^\s*interface\s+output\s*:\s+(?P<interface_output>.*)$')

        #counter bytes long:                   24686856
        p2_10 = re.compile(r'^\s*counter\s+bytes\s+long\s*:\s+(?P<counter_bytes_long>\d+)$')

        #counter packets long:                 62620
        p2_11 = re.compile(r'^\s*counter\s+packets\s+long\s*:\s+(?P<counter_packets_long>\d+)$')

        #timestamp abs first:                  15:53:01.433
        p2_12 = re.compile(r'^\s*timestamp\s+abs\s+first\s*:\s+(?P<timestamp_abs_first>[\d\:\.]+)$')

        #timestamp abs last:                   15:53:05.612
        p2_13 = re.compile(r'^\s*timestamp\s+abs\s+last\s*:\s+(?P<timestamp_abs_last>[\d\:\.]+)$')

        #flow end reason:                      Not determined
        p2_14 = re.compile(r'^\s*flow\s+end\s+reason\s*:\s+(?P<flow_end_reason>.*)$')

        #connection initiator:                 Initiator
        p2_15 = re.compile(r'^\s*connection\s+initiator\s*:\s+(?P<connection_initiator>.*)$')

        #interface overlay session id input:   0
        p2_16 = re.compile(r'^\s*interface\s+overlay\s+session\s+id\s+input\s*:\s+(?P<interface_overlay_session_id_input>\d+)$')

        #interface overlay session id output:  42
        p2_17 = re.compile(r'^\s*interface\s+overlay\s+session\s+id\s+output\s*:\s+(?P<interface_overlay_session_id_output>\d+)$')

        #connection connection id long:        0x9288A0F00018F2AD
        p2_18 = re.compile(r'^\s*connection\s+connection\s+id\s+long\s*:\s+(?P<connection_connection_id_long>.*)$')

        #drop cause id:                        0
        p2_19 = re.compile(r'^\s*drop\s+cause\s+id\s*:\s+(?P<drop_cause_id>\d+)$')

        #counter bytes drop long:              0
        p2_20 = re.compile(r'^\s*counter\s+bytes\s+drop\s+long\s*:\s+(?P<counter_bytes_drop_long>\d+)$')

        #sdwan sla not met :                   0
        p2_21 = re.compile(r'^\s*sdwan\s+sla\s+not\s+met\s*:\s+(?P<sdwan_sla_not_met>\d+)$')

        #sdwan preferred color not met :       0
        p2_22 = re.compile(r'^\s*sdwan\s+preferred\s+color\s+not\s+met\s*:\s+(?P<sdwan_preferred_color_not_met>\d+)$')

        #sdwan queue id :                      2
        p2_23 = re.compile(r'^\s*sdwan\s+queue\s+id\s*:\s+(?P<sdwan_queue_id>\d+)$')

        #counter packets drop long:            0
        p2_24 = re.compile(r'^\s*counter\s+packets\s+drop\s+long\s*:\s+(?P<counter_packets_drop_long>\d+)$')

        #ip tos:                               0x00
        p2_25 = re.compile(r'^\s*ip\s+tos\s*:\s+(?P<ip_tos>.*)$')

        #ip dscp:                              0x00
        p2_26 = re.compile(r'^\s*ip\s+dscp\s*:\s+(?P<ip_dscp>.*)$')

        #ip dscp output:                       0x00
        p2_27 = re.compile(r'^\s*ip\s+dscp\s+output\s*:\s+(?P<ip_dscp_output>.*)$')

        #application name:                     layer7 unknown
        p2_28 = re.compile(r'^\s*application\s+name\s*:\s+(?P<application_name>.*)$')


        for line in output.splitlines():

            #  Cache type:                               Normal (Platform cache)
            m = p1_1.match(line)
            if m:
                group = m.groupdict()
                ret_dict['cache_type'] = group['cache_type']

            #  Cache size:                              1000000
            m = p1_2.match(line)
            if m:
                group = m.groupdict()
                ret_dict['cache_size'] = group['cache_size']

            #  Current entries:                               5
            m = p1_3.match(line)
            if m:
                group = m.groupdict()
                ret_dict['current_entries'] = group['current_entries']

            #  High Watermark:                          1003094
            m = p1_4.match(line)
            if m:
                group = m.groupdict()
                ret_dict['high_watermark'] = group['high_watermark']

            #  Flows added:                          2470340673
            m = p1_5.match(line)
            if m:
                group = m.groupdict()
                ret_dict['flows_added'] = group['flows_added']

            #  Flows not added:                      26936258373
            m = p1_6.match(line)
            if m:
                group = m.groupdict()
                ret_dict['flows_not_added'] = group['flows_not_added']

            #  Flows aged:                           2470340668
            m = p1_7.match(line)
            if m:
                group = m.groupdict()
                ret_dict['flows_aged'] = group['flows_aged']

            #IPV4 SOURCE ADDRESS:                  121.0.5.2
            m = p2_1.match(line)
            if m:
                group = m.groupdict()
                index += 1
                flow_dict = ret_dict.setdefault('flows', {}).setdefault(index, {})
                flow_dict['ipv4_source_address'] = group['ipv4_source_address']

            #IPV4 DESTINATION ADDRESS:             106.0.5.2
            m = p2_2.match(line)
            if m:
                group = m.groupdict()
                flow_dict['ipv4_destination_address'] = group['ipv4_destination_address']

            #TRNS SOURCE PORT:                     1025
            m = p2_3.match(line)
            if m:
                group = m.groupdict()
                flow_dict['source_port'] = group['source_port']

            #TRNS DESTINATION PORT:                63
            m = p2_4.match(line)
            if m:
                group = m.groupdict()
                flow_dict['destination_port'] = group['destination_port']

            #IP VPN ID:                            5
            m = p2_5.match(line)
            if m:
                group = m.groupdict()
                flow_dict['vpn_id'] = group['vpn_id']

            #IP PROTOCOL:                          17
            m = p2_6.match(line)
            if m:
                group = m.groupdict()
                flow_dict['ip_protocol'] = group['ip_protocol']
                
            #tcp flags:                            0x18
            m = p2_7.match(line)
            if m:
                group = m.groupdict()
                flow_dict['tcp_flags'] = group['tcp_flags']

            #interface input:                      Hu0/1/2.5
            m = p2_8.match(line)
            if m:
                group = m.groupdict()
                flow_dict['interface_input'] = group['interface_input']

            #interface output:                     Hu0/1/0.3
            m = p2_9.match(line)
            if m:
                group = m.groupdict()
                flow_dict['interface_output'] = group['interface_output']

            #counter bytes long:                   24686856
            m = p2_10.match(line)
            if m:
                group = m.groupdict()
                flow_dict['counter_bytes_long'] = group['counter_bytes_long']

            #counter packets long:                 62620
            m = p2_11.match(line)
            if m:
                group = m.groupdict()
                flow_dict['counter_packets_long'] = group['counter_packets_long']

            #timestamp abs first:                  15:53:01.433
            m = p2_12.match(line)
            if m:
                group = m.groupdict()
                flow_dict['timestamp_abs_first'] = group['timestamp_abs_first']

            #timestamp abs last:                   15:53:05.612
            m = p2_13.match(line)
            if m:
                group = m.groupdict()
                flow_dict['timestamp_abs_last'] = group['timestamp_abs_last']

            #flow end reason:                      Not determined
            m = p2_14.match(line)
            if m:
                group = m.groupdict()
                flow_dict['flow_end_reason'] = group['flow_end_reason']

            #connection initiator:                 Initiator
            m = p2_15.match(line)
            if m:
                group = m.groupdict()
                flow_dict['connection_initiator'] = group['connection_initiator']

            #interface overlay session id input:   0
            m = p2_16.match(line)
            if m:
                group = m.groupdict()
                flow_dict['interface_overlay_session_id_input'] = group['interface_overlay_session_id_input']

            #interface overlay session id output:  42
            m = p2_17.match(line)
            if m:
                group = m.groupdict()
                flow_dict['interface_overlay_session_id_output'] = group['interface_overlay_session_id_output']

            #connection connection id long:        0x9288A0F00018F2AD
            m = p2_18.match(line)
            if m:
                group = m.groupdict()
                flow_dict['connection_connection_id_long'] = group['connection_connection_id_long']

            #drop cause id:                        0
            m = p2_19.match(line)
            if m:
                group = m.groupdict()
                flow_dict['drop_cause_id'] = group['drop_cause_id']

            #counter bytes drop long:              0
            m = p2_20.match(line)
            if m:
                group = m.groupdict()
                flow_dict['counter_bytes_drop_long'] = group['counter_bytes_drop_long']

            #sdwan sla not met :                   0
            m = p2_21.match(line)
            if m:
                group = m.groupdict()
                flow_dict['sdwan_sla_not_met'] = group['sdwan_sla_not_met']

            #sdwan preferred color not met :       0
            m = p2_22.match(line)
            if m:
                group = m.groupdict()
                flow_dict['sdwan_preferred_color_not_met'] = group['sdwan_preferred_color_not_met']

            #sdwan queue id :                      2
            m = p2_23.match(line)
            if m:
                group = m.groupdict()
                flow_dict['sdwan_queue_id'] = group['sdwan_queue_id']

            #counter packets drop long:            0
            m = p2_24.match(line)
            if m:
                group = m.groupdict()
                flow_dict['counter_packets_drop_long'] = group['counter_packets_drop_long']

            #ip tos:                               0x00
            m = p2_25.match(line)
            if m:
                group = m.groupdict()
                flow_dict['ip_tos'] = group['ip_tos']

            #ip dscp:                              0x00
            m = p2_26.match(line)
            if m:
                group = m.groupdict()
                flow_dict['ip_dscp'] = group['ip_dscp']

            #ip dscp output:                       0x00
            m = p2_27.match(line)
            if m:
                group = m.groupdict()
                flow_dict['ip_dscp_output'] = group['ip_dscp_output']

            #application name:                     layer7 unknown
            m = p2_28.match(line)
            if m:
                group = m.groupdict()
                flow_dict['application_name'] = group['application_name']

        return ret_dict


class ShowSamplerSchema(MetaParser):
    """schema for 'show sampler {sampler name }'"""
    schema = {
        "export_id":{
            Any():{
                "description": str,
                "type": str,
                "rate":str,
                "samples": int,
                "requests": int,
                "users": str,
            }
        }
    }

class ShowSampler(ShowSamplerSchema):
    """parser for the command ' show sampler {sampler name}'"""

    cli_command = 'show sampler {name}'

    def cli(self, name='', output=None):
        if output is None:
            cmd = self.cli_command.format(name=name)
            output = self.device.execute(cmd)

        ret_dict = {}

        # Export_ID     Description	Type		rate		samples		requests   users
        # 2	         Userdefined	Random		1outof1000	0		0	flowmonitorm4(ip,Vl100,Input)0outof0
        p1 = re.compile(r"^(?P<export_id>\d+)\s+(?P<description>.+?)\s+(?P<type>\S+)\s+(?P<rate>.+?)\s+(?P<samples>\d+)\s+(?P<requests>\d+)\s+(?P<users>.+?)$")

        for line in output.splitlines():
            line = line.strip()
            
            # Export_ID     Description	Type		rate		samples		requests   users
            # 2	        Userdefined	    Random		1outof1000	0		0	flowmonitorm4(ip,Vl100,Input)0outof0
            
            m = p1.match(line)

            if m:
                group = m.groupdict()
                export_id_dict = (
                    ret_dict.setdefault("export_id",{}).setdefault(group["export_id"], {})
                )
                export_id_dict.update(
                    {
                        "description": group["description"],
                        "type": group["type"],
                        "rate":group["rate"],
                        "samples": int(group["samples"]),
                        "requests": int(group["requests"]),
                        "users": group["users"],
                    }
                )
            continue
            
        return ret_dict


class ShowFlowMonitorS1InputCacheFilterSchema(MetaParser):
    ''' Schema for 
        * show flow monitor {name} cache filter {ip_version} source address {src_addr} {ip_version} destination address {dst_addr} format table
    '''
    schema = {
        'cache_type': str,
        'cache_size': int,
        'current_entries': int,
        'flows_added': int,
        'flows_aged': {
            'total': int,
            Optional('active_timeout_secs'): int,
            Optional('active_timeout'): int,
            Optional('inactive_timeout_secs'): int,
            Optional('inactive_timeout'): int,

        },
        'entries':{
            Any(): {
                'src_addr': str,
                'dst_addr': str,
                'interface': str,
                'flow_cts_src_group_tag': int,
                'flow_cts_dst_group_tag': int,
                'ip_version': int,
                'ip_prot': int,
                'ip_ttl': int,
                'pkts_long': int,
            }
        }
    }

class ShowFlowMonitorS1InputCacheFilter(ShowFlowMonitorS1InputCacheFilterSchema):
    ''' Parser for 
        * show flow monitor {name} cache filter {ip_version} source address {src_addr} {ip_version} destination address {dst_addr} format table
    '''
    
    cli_command = 'show flow monitor {name} cache filter {ip_version} source address {src_addr} {ip_version_2} destination address {dst_addr} format table'

    def cli(self, name, ip_version, src_addr, dst_addr, ip_version_2=None, output=None):
        if output is None:
            cmd = self.cli_command.format(name=name, ip_version=ip_version, src_addr=src_addr, dst_addr=dst_addr, ip_version_2=ip_version_2)
            output = self.device.execute(cmd)

        # Cache type: Normal (Platform cache)
        p1 = re.compile(r'^Cache +type:\s+(?P<cache_type>[\S\s]+)$')

        # Cache size: 10000
        p2 = re.compile(r'^Cache +size:\s+(?P<cache_size>\d+)$')

        # Current entries: 6
        p3 = re.compile(r'^Current +entries:\s+(?P<current_entries>\d+)$')

        # Flows added: 78
        p4 = re.compile(r'^Flows +added:\s+(?P<flows_added>\d+)$')

        # Flows aged: 72
        p5 = re.compile(r'^Flows +aged:\s+(?P<flows_aged>\d+)$')

        # Active timeout (60 secs) 36
        p6 = re.compile(r"^Active timeout +\((?P<active_timeout_secs>\d+) secs\) +(?P<active_timeout>\d+)$")

        # Inactive timeout (60 secs) 36
        p7 = re.compile(r"^Inactive timeout +\((?P<inactive_timeout_secs>\d+) secs\) +(?P<inactive_timeout>\d+)$")

        # 100:1::123	   200:1::123	  Tw1/0/25	          100	                      0	              6	          59	   63	    13746
        # 100.1.1.123      200.1.1.123     Tw1/0/25           100                         0               4           61       64       13978
        p8 = re.compile(r'^(?P<src_addr>(\d+\.\d+\.\d+\.\d+|[a-fA-F0-9:]+))\s+(?P<dst_addr>(\d+\.\d+\.\d+\.\d+|[a-fA-F0-9:]+))\s+(?P<interface>\S+)\s+(?P<flow_cts_src_group_tag>\d+)\s+(?P<flow_cts_dst_group_tag>\d+)\s+(?P<ip_version>\d+)\s+(?P<ip_prot>\d+)\s+(?P<ip_ttl>\d+)\s+(?P<pkts_long>\d+)$')

        ret_dict = {}

        for line in output.splitlines():
            line = line.strip()

            # Cache type: Normal (Platform cache)
            m = p1.match(line)
            if m:
                ret_dict['cache_type'] = m.groupdict()['cache_type']
                continue

            # Cache size
            m = p2.match(line)
            if m:
                ret_dict['cache_size'] = int(m.groupdict()['cache_size'])
                continue

            # Current entries
            m = p3.match(line)
            if m:
                ret_dict['current_entries'] = int(m.groupdict()['current_entries'])
                continue

            # Flows added
            m = p4.match(line)
            if m:
                ret_dict['flows_added'] = int(m.groupdict()['flows_added'])
                continue

            # Flows aged
            m = p5.match(line)
            if m:
                ret_dict.setdefault('flows_aged', {})['total'] = int(m.groupdict()['flows_aged'])
                continue

            # Active timeout 
            m = p6.match(line)
            if m:
                group = m.groupdict()
                ret_dict['flows_aged'].update({k: int(v) for k, v in group.items()})
                continue

            # Inactive timeout
            m = p7.match(line)
            if m:
                group = m.groupdict()
                ret_dict['flows_aged'].update({k: int(v) for k, v in group.items()})
                continue
            
            # 100:1::123	   200:1::123	  Tw1/0/25	          100	                      0	              6	          59	   63	    13746
            # 100.1.1.123      200.1.1.123      Tw1/0/25           100                       0                4           61       64       13978
            m = p8.match(line)
            if m:
                group = m.groupdict()
                index = len(ret_dict.get('entries', {})) + 1
                entry_dict = ret_dict.setdefault('entries', {}).setdefault(index, {})
                entry_dict.update({
                    'src_addr': group['src_addr'],
                    'dst_addr': group['dst_addr'],
                    'interface':  (group['interface']),
                    'flow_cts_src_group_tag': int(group['flow_cts_src_group_tag']),
                    'flow_cts_dst_group_tag': int(group['flow_cts_dst_group_tag']),
                    'ip_version': int(group['ip_version']),
                    'ip_prot': int(group['ip_prot']),
                    'ip_ttl': int(group['ip_ttl']),
                    'pkts_long': int(group['pkts_long']),
                })
        
        return ret_dict
        
        
class ShowRunningConfigFlowMonitorExpandSchema(MetaParser):
    """Schema for 'show running-config flow monitor {name} expand'"""
    schema = {
        'flow_monitor': {
            Any(): {
                'record': str,
                'exporters': ListOf(str),
                'cache_entries': int,
            }
        },
        'flow_record': {
            Any(): {
                'matches': ListOf(str),
                Optional('collects'): ListOf(str),
            }
        },
        'flow_exporter': {
            Any(): {
                'destination': str,
                'source': str,
                'dscp': int,
                'ttl': int,
                'transport_protocol': str,
                'port': int,
                Optional('match_counter_packets_long_gt'): int,
                Optional('export_protocol'): str,
            }
        }
    }

class ShowRunningConfigFlowMonitorExpand(ShowRunningConfigFlowMonitorExpandSchema):
    """Parser for 'show running-config flow monitor {monitor_name} expand'"""

    cli_command = 'show running-config flow monitor {monitor_name} expand'

    def cli(self, monitor_name, output=None):
        if output is None:
            cmd = self.cli_command.format(monitor_name=monitor_name)
            output = self.device.execute(cmd)

        ret_dict = {}
        current_section = None

        # flow record DreamLine-Record
        p1 = re.compile(r'^flow\s+record\s+(?P<record_name>\S+)$')

        # match ipv4 protocol
        # match datalink mac source address input
        p2 = re.compile(r'^match\s+(?P<match_field>.*)$')

        # collect counter bytes
        p3 = re.compile(r'^collect\s+(?P<collect_field>.*)$')

        # flow exporter DDoS-Exporter
        p4 = re.compile(r'^flow\s+exporter\s+(?P<exporter_name>\S+)$')

        # destination 220.64.0.236
        p5 = re.compile(r'^destination\s+(?P<destination>\S+)$')

        # source Loopback0
        p6 = re.compile(r'^source\s+(?P<source>\S+)$')

        # dscp 57
        p7 = re.compile(r'^dscp\s+(?P<dscp>\d+)$')

        # ttl 67
        p8 = re.compile(r'^ttl\s+(?P<ttl>\d+)$')

        # transport udp 5000
        p9 = re.compile(r'^transport\s+(?P<protocol>\S+)\s+(?P<port>\d+)$')

        # match counter packets long gt 456677
        p10 = re.compile(r'^match\s+counter\s+packets\s+long\s+gt\s+(?P<match_counter_packets_long_gt>\d+)$')

        # export-protocol ipfix
        p11 = re.compile(r'^export-protocol\s+(?P<export_protocol>\S+)$')

        # flow monitor DreamLine-Monitor
        p12 = re.compile(r'^flow\s+monitor\s+(?P<monitor_name>\S+)$')

        # exporter DDoS-Exporter
        p13 = re.compile(r'^exporter\s+(?P<exporter_name>\S+)$')

        # cache entries 40000
        p14 = re.compile(r'^cache\s+entries\s+(?P<cache_entries>\d+)$')

        # record DreamLine-Record
        p15 = re.compile(r'^record\s+(?P<record_name>\S+)$')

        for line in output.splitlines():

            line = line.strip()

            # flow record DreamLine-Record
            m = p1.match(line)
            if m:
                group = m.groupdict()
                record_name = group['record_name']
                record_dict = ret_dict.setdefault('flow_record', {}).setdefault(record_name, {})
                current_section = 'flow_record'
                continue

            # match ipv4 protocol
            m = p2.match(line)
            if m and current_section == 'flow_record':
                group = m.groupdict()
                matches = record_dict.setdefault('matches', [])
                matches.append(group['match_field'])
                continue

            # collect counter bytes
            m = p3.match(line)
            if m and current_section == 'flow_record':
                group = m.groupdict()
                collects = record_dict.setdefault('collects', [])
                collects.append(group['collect_field'])
                continue

            # flow exporter DDoS-Exporter
            m = p4.match(line)
            if m:
                group = m.groupdict()
                exporter_name = group['exporter_name']
                exporter_dict = ret_dict.setdefault('flow_exporter', {}).setdefault(exporter_name, {})
                current_section = 'flow_exporter'
                continue

            # destination 220.64.0.236
            m = p5.match(line)
            if m and current_section == 'flow_exporter':
                group = m.groupdict()
                exporter_dict['destination'] = group['destination']
                continue

            # source Loopback0
            m = p6.match(line)
            if m and current_section == 'flow_exporter':
                group = m.groupdict()
                exporter_dict['source'] = group['source']
                continue

            # dscp 57
            m = p7.match(line)
            if m and current_section == 'flow_exporter':
                group = m.groupdict()
                exporter_dict['dscp'] = int(group['dscp'])
                continue

            # ttl 67
            m = p8.match(line)
            if m and current_section == 'flow_exporter':
                group = m.groupdict()
                exporter_dict['ttl'] = int(group['ttl'])
                continue

            # transport udp 5000
            m = p9.match(line)
            if m and current_section == 'flow_exporter':
                group = m.groupdict()
                exporter_dict['transport_protocol'] = group['protocol']
                exporter_dict['port'] = int(group['port'])
                continue

            # match counter packets long gt 456677
            m = p10.match(line)
            if m and current_section == 'flow_exporter':
                group = m.groupdict()
                exporter_dict['match_counter_packets_long_gt'] = int(group['match_counter_packets_long_gt'])
                continue

            # export-protocol ipfix
            m = p11.match(line)
            if m and current_section == 'flow_exporter':
                group = m.groupdict()
                exporter_dict['export_protocol'] = group['export_protocol']
                continue

            # flow monitor DreamLine-Monitor
            m = p12.match(line)
            if m:
                group = m.groupdict()
                monitor_name = group['monitor_name']
                monitor_dict = ret_dict.setdefault('flow_monitor', {}).setdefault(monitor_name, {})
                current_section = 'flow_monitor'
                continue

            # exporter DDoS-Exporter
            m = p13.match(line)
            if m and current_section == 'flow_monitor':
                group = m.groupdict()
                exporters = monitor_dict.setdefault('exporters', [])
                exporters.append(group['exporter_name'])
                continue

            # cache entries 40000
            m = p14.match(line)
            if m and current_section == 'flow_monitor':
                group = m.groupdict()
                monitor_dict['cache_entries'] = int(group['cache_entries'])
                continue

            # record DreamLine-Record
            m = p15.match(line)
            if m and current_section == 'flow_monitor':
                group = m.groupdict()
                monitor_dict['record'] = group['record_name']
                continue

        return ret_dict
        
class ShowFlowInterfaceSchema(MetaParser):
    """Schema for 'show flow interface'"""
    schema = {
        'interface': {
            Any(): {
                'fnf': {
                    Any(): {  # Monitor name
                        'direction': {
                            Any(): {  # Input or Output
                                'traffic': {
                                    'type': str,
                                    Optional('sampler'): str,
                                    Optional('status'): str,
                                }
                            }
                        }
                    }
                }
            }
        }
    }
class ShowFlowInterface(ShowFlowInterfaceSchema):
    """Parser for 'show flow interface'"""

    cli_command = 'show flow interface'

    def cli(self, output=None):
        if output is None:
            output = self.device.execute(self.cli_command)

        ret_dict = {}

        # Interface Vlan300
        p1 = re.compile(r'^Interface\s+(?P<interface>\S+)$')

        # FNF:  monitor:          FlowMonitor-1
        p2 = re.compile(r'^FNF:\s+monitor:\s+(?P<monitor>\S+)$')

        # direction:        Input
        p3 = re.compile(r'^direction:\s+(?P<direction>\S+)$')

        # traffic(ip):      sampler Netflow-Sample
        # traffic(ip):      on
        p4 = re.compile(r'^traffic\((?P<type>\S+)\):\s*(sampler\s+(?P<sampler>\S+)|(?P<status>on))$')

        current_interface = None
        current_monitor = None

        for line in output.splitlines():
            line = line.strip()

            # Interface Vlan300
            m = p1.match(line)
            if m:
                group = m.groupdict()
                current_interface = group['interface']
                intf_dict = ret_dict.setdefault('interface', {}).setdefault(current_interface, {})
                continue

            # FNF:  monitor:          FlowMonitor-1
            m = p2.match(line)
            if m:
                group = m.groupdict()
                current_monitor = group['monitor']
                fnf_dict = intf_dict.setdefault('fnf', {}).setdefault(current_monitor, {})
                continue

            # direction:        Input
            m = p3.match(line)
            if m:
                group = m.groupdict()
                direction = group['direction']
                direction_dict = fnf_dict.setdefault('direction', {}).setdefault(direction, {})
                continue

            # traffic(ip):      sampler Netflow-Sample
            # traffic(ip):      on
            m = p4.match(line)
            if m:
                group = m.groupdict()
                traffic_dict = direction_dict.setdefault('traffic', {})
                traffic_dict['type'] = group['type']
                if group.get('sampler'):
                    traffic_dict['sampler'] = group['sampler']
                elif group.get('status') == 'on':
                    traffic_dict['status'] = 'on'
                continue

        return ret_dict
        
# =========================================================
# schema for 'show flow monitor {monitor_name} cache sort application name top {top_count}'
#            'show flow monitor {monitor_name} cache sort connection client counter bytes network long top {top_count}'
# =========================================================

class ShowFlowMonitorCacheSortSchema(MetaParser):
    """
    Schema for:
        show flow monitor {monitor_name} cache sort application name top {top_count}
        show flow monitor {monitor_name} cache sort connection client counter bytes network long top {top_count} 
    """
    schema = {
        'index': {
            Any(): {  
                'trns_source_port': int,
                'trns_destination_port': int,
                'connection_ipv4_initiator_address': str,
                'connection_ipv4_responder_address': str,
                'connection_responder_port': int,
                'flow_obs_point_id': int,
                'ip_version': int,
                'ip_protocol': int,
                'application_name': str,
                'interface_input': str,
                'flow_direction': str,
                'flow_cts_source_group_tag': int,
                'counter_bytes_long': int,
                'timestamp_abs_first': str,
                'timestamp_abs_last': str,
                'connection_initiator': str,
                'connection_count_new': int,
                'connection_server_packets_counter': int,
                'connection_client_packets_counter': int,
                'connection_initiator_port': int,
                'connection_server_network_bytes_counter': int,
                'connection_client_network_bytes_counter': int,
            }
        }
    }

# =========================================================
# Parser for 'show flow monitor {monitor_name} cache sort application name top {top_count}'
#            'show flow monitor {monitor_name} cache sort connection client counter bytes network long top {top_count}'
# =========================================================

class ShowFlowMonitorCacheSort(ShowFlowMonitorCacheSortSchema):

    cli_command = [
        'show flow monitor {monitor_name} cache sort application name top {top_count}',
        'show flow monitor {monitor_name} cache sort connection {connetion_type} counter bytes network long top {top_count}'
        ]

    def cli(self, monitor_name='',top_count='',connetion_type=''):

        if connetion_type:
            output = self.device.execute(self.cli_command[1].format(monitor_name=monitor_name, top_count=top_count, connetion_type=connetion_type))

        else:
            output = self.device.execute(self.cli_command[0].format(monitor_name=monitor_name, top_count=top_count))

        # Initialize dictionary to hold parsed data
        ret_dict = {}
        
        # Flow counter
        index = 0
        
        # Current flow dict pointer
        index_dict = None
        
        # TRNS SOURCE PORT:                         68 
        p1 = re.compile(r'^TRNS SOURCE PORT:\s+(?P<trns_source_port>\d+)$')
        
        # TRNS DESTINATION PORT:                    67 
        p2 = re.compile(r'^TRNS DESTINATION PORT:\s+(?P<trns_destination_port>\d+)$')
        
        # CONNECTION IPV4 INITIATOR ADDRESS:        0.0.0.1 
        p3 = re.compile(r'^CONNECTION IPV4 INITIATOR ADDRESS:\s+(?P<connection_ipv4_initiator_address>[\d\.]+)$')
        
        # CONNECTION IPV4 RESPONDER ADDRESS:        255.255.255.255 
        p4 = re.compile(r'^CONNECTION IPV4 RESPONDER ADDRESS:\s+(?P<connection_ipv4_responder_address>[\d\.]+)$')
        
        # CONNECTION RESPONDER PORT:                67 
        p5 = re.compile(r'^CONNECTION RESPONDER PORT:\s+(?P<connection_responder_port>\d+)$')
        
        # FLOW OBSPOINT ID:                         9 
        p6 = re.compile(r'^FLOW OBSPOINT ID:\s+(?P<flow_obs_point_id>\d+)$')
        
        # IP VERSION:                               4 
        p7 = re.compile(r'^IP VERSION:\s+(?P<ip_version>\d+)$')
        
        # IP PROTOCOL:                              17 
        p8 = re.compile(r'^IP PROTOCOL:\s+(?P<ip_protocol>\d+)$')
        
        # APPLICATION NAME:                         layer7 dhcp 
        p9 = re.compile(r'^APPLICATION NAME:\s+(?P<application_name>.+)$')
        
        # interface input:                          Gi3/0/1 
        p10 = re.compile(r'^interface input:\s+(?P<interface_input>.+)$')
        
        # flow direction:                           Input 
        p11 = re.compile(r'^flow direction:\s+(?P<flow_direction>.+)$')
        
        # flow cts source group tag:                0 
        p12 = re.compile(r'^flow cts source group tag:\s+(?P<flow_cts_source_group_tag>\d+)$')
        
        # counter bytes long:                       248000
        p13 = re.compile(r'^counter bytes long:\s+(?P<counter_bytes_long>\d+)$')
        
        # timestamp abs first:                      02:24:07.000
        p14 = re.compile(r'^timestamp abs first:\s+(?P<timestamp_abs_first>.+)$')
        
        # timestamp abs last:                       02:24:17.000 
        p15 = re.compile(r'^timestamp abs last:\s+(?P<timestamp_abs_last>.+)$')
        
        # connection initiator:                     Initiator 
        p16 = re.compile(r'^connection initiator:\s+(?P<connection_initiator>.+)$')
        
        # connection count new:                     0
        p17 = re.compile(r'^connection count new:\s+(?P<connection_count_new>\d+)$')
        
        # connection server packets counter:        0 
        p18 = re.compile(r'^connection server packets counter:\s+(?P<connection_server_packets_counter>\d+)$')
        
        # connection client packets counter:        500 
        p19 = re.compile(r'^connection client packets counter:\s+(?P<connection_client_packets_counter>\d+)$')
        
        # connection initiator port:                68 
        p20 = re.compile(r'^connection initiator port:\s+(?P<connection_initiator_port>\d+)$')
        
        # connection server network bytes counter:  0 
        p21 = re.compile(r'^connection server network bytes counter:\s+(?P<connection_server_network_bytes_counter>\d+)$')
        
        # connection client network bytes counter:  248000 
        p22 = re.compile(r'^connection client network bytes counter:\s+(?P<connection_client_network_bytes_counter>\d+)$')
        
        for line in output.splitlines():
            line = line.strip()
            if not line:
                continue
                
            # TRNS SOURCE PORT:                         68 
            m = p1.match(line)
            if m:
                index += 1
                index_dict = ret_dict.setdefault("index", {}).setdefault(index, {})
                index_dict['trns_source_port'] = int(m.group('trns_source_port'))
                continue
        
            if index_dict is None:
                continue
            
            # TRNS DESTINATION PORT:                    67 
            m = p2.match(line)
            if m:
                index_dict['trns_destination_port'] = int(m.group('trns_destination_port'))
                continue
            
            # CONNECTION IPV4 INITIATOR ADDRESS:        0.0.0.1 
            m = p3.match(line)
            if m:
                index_dict['connection_ipv4_initiator_address'] = m.group('connection_ipv4_initiator_address')
                continue
        
            # CONNECTION IPV4 RESPONDER ADDRESS:        255.255.255.255 
            m = p4.match(line)
            if m:
                index_dict['connection_ipv4_responder_address'] = m.group('connection_ipv4_responder_address')
                continue
        
            # CONNECTION RESPONDER PORT:                67 
            m = p5.match(line)
            if m:
                index_dict['connection_responder_port'] = int(m.group('connection_responder_port'))
                continue
        
            # FLOW OBSPOINT ID:                         9 
            m = p6.match(line)
            if m:
                index_dict['flow_obs_point_id'] = int(m.group('flow_obs_point_id'))
                continue
        
            # IP VERSION:                               4 
            m = p7.match(line)
            if m:
                index_dict['ip_version'] = int(m.group('ip_version'))
                continue
        
            # IP PROTOCOL:                              17 
            m = p8.match(line)
            if m:
                index_dict['ip_protocol'] = int(m.group('ip_protocol'))
                continue
        
            # APPLICATION NAME:                         layer7 dhcp 
            m = p9.match(line)
            if m:
                index_dict['application_name'] = m.group('application_name')
                continue
        
            # interface input:                          Gi3/0/1 
            m = p10.match(line)
            if m:
                index_dict['interface_input'] = m.group('interface_input')
                continue
        
            # flow direction:                           Input 
            m = p11.match(line)
            if m:
                index_dict['flow_direction'] = m.group('flow_direction')
                continue
        
            # flow cts source group tag:                0 
            m = p12.match(line)
            if m:
                index_dict['flow_cts_source_group_tag'] = int(m.group('flow_cts_source_group_tag'))
                continue
        
            # counter bytes long:                       248000 
            m = p13.match(line)
            if m:
                index_dict['counter_bytes_long'] = int(m.group('counter_bytes_long'))
                continue
        
            # timestamp abs first:                      02:24:07.000
            m = p14.match(line)
            if m:
                index_dict['timestamp_abs_first'] = m.group('timestamp_abs_first')
                continue
        
            # timestamp abs last:                       02:24:17.000 
            m = p15.match(line)
            if m:
                index_dict['timestamp_abs_last'] = m.group('timestamp_abs_last')
                continue
        
            # connection initiator:                     Initiator 
            m = p16.match(line)
            if m:
                index_dict['connection_initiator'] = m.group('connection_initiator')
                continue
        
            # connection count new:                     0 
            m = p17.match(line)
            if m:
                index_dict['connection_count_new'] = int(m.group('connection_count_new'))
                continue
        
            # connection server packets counter:        0 
            m = p18.match(line)
            if m:
                index_dict['connection_server_packets_counter'] = int(m.group('connection_server_packets_counter'))
                continue
        
            # connection client packets counter:        500 
            m = p19.match(line)
            if m:
                index_dict['connection_client_packets_counter'] = int(m.group('connection_client_packets_counter'))
                continue
        
            # connection initiator port:                68 
            m = p20.match(line)
            if m:
                index_dict['connection_initiator_port'] = int(m.group('connection_initiator_port'))
                continue
        
            # connection server network bytes counter:  0 
            m = p21.match(line)
            if m:
                index_dict['connection_server_network_bytes_counter'] = int(m.group('connection_server_network_bytes_counter'))
                continue
        
            # connection client network bytes counter:  248000 
            m = p22.match(line)
            if m:
                index_dict['connection_client_network_bytes_counter'] = int(m.group('connection_client_network_bytes_counter'))
                continue
                
        return ret_dict
