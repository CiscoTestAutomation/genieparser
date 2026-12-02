"""show_acl.py
   supported commands:
     *  show access-lists
    * show ip access-list outbound
    * show ip access-list inbound
"""

# Python
import re
import random

# Metaparser
from genie.metaparser import MetaParser
from genie.metaparser.util.schemaengine import (Schema,
                                                Any,
                                                Optional,
                                                Or,
                                                And,
                                                Default,
                                                Use,
                                                ListOf)

# import parser utils
from genie.libs.parser.utils.common import Common


class ShowAccessListsSchema(MetaParser):
    """Schema for show access-lists
                  show access-lists <acl>
                  show ip access-lists
                  show ip access-lists <acl>
                  show ipv6 access-list
                  show ipv6 access-list <acl>"""
    schema = {
        Any():{
            'name': str,
            'type': str,
            'acl_type': str, # 'standard', 'extended' or 'ipv6'
            Optional('per_user'): bool,
            Optional('aces'): {
                Any(): {
                    'name': str,
                    'matches': {
                        Optional('l2'): {
                            'eth': {
                                'destination_mac_address': str,
                                'source_mac_address': str,
                                Optional('ether_type'): str,
                                Optional('cos'): int,
                                Optional('vlan'): int,
                                Optional('protocol_family'): str,
                                Optional('lsap'): str,
                            }
                        },
                        Optional('l3'): {
                            Any(): {   # protocols
                                Optional('dscp'): str,
                                Optional('ttl'): int,
                                Optional('ttl_operator'): str,
                                'protocol': str,
                                Optional('precedence'): str,
                                Optional('precedence_code'): int,
                                Optional('destination_network'): {
                                    Any(): {
                                        'destination_network': str,
                                    }
                                },
                                Optional('source_network'): {
                                    Any(): {
                                        'source_network': str,
                                    }
                                }
                            },
                        },
                        Optional('l4'): {
                            Any(): {   # protocols
                                Optional('type'): int,
                                Optional('code'): int,
                                Optional('acknowledgement_number'): int,
                                Optional('data_offset'): int,
                                Optional('reserved'): int,
                                Optional('flags'): str,
                                Optional('window_size'): int,
                                Optional('urgent_pointer'): int,
                                Optional('options'): int,
                                Optional('options_name'): str,
                                Optional('established'): bool,
                                Optional('source_port'): {
                                    Optional('range'): {
                                        'lower_port': int,
                                        'upper_port': int,
                                    },
                                    Optional('operator'): {
                                        'operator': str,
                                        'port': str,
                                    }
                                },
                                Optional('destination_port'): {
                                   Optional('range'): {
                                        'lower_port': int,
                                        'upper_port': int,
                                    },
                                    Optional('operator'): {
                                        'operator': str,                                        
                                        'port': int,
                                    }
                                },
                                Optional('msg_type'): str,
                            }
                        },
                    },
                    'actions': {
                        'forwarding': str,
                        Optional('logging'): str,
                    },
                    Optional('time_range'): {
                        'name': str,
                        Optional('status'): str,
                    },
                    Optional('statistics'): {
                        'matched_packets': Or(int,str)
                    }
                }
            }
        }
    }

class ShowAccessLists(ShowAccessListsSchema):
    """Parser for show access-lists
                  show access-lists <acl>"""

    OPT_MAP = {
        'add-ext':       147,
       'any-options':   random.randint(0, 255),
       'com-security':  134,
       'dps':           151,
       'encode':        15,
       'eool':          0,
       'ext-ip':        145,
       'ext-security':  133,
       'finn':          205,
       'imitd':         144,
       'lsr':           131,
       'mtup':          11,
       'mtur':          12,
       'no-op':         1,
       'nsapa':         150,
       'record-route':  7,
       'router-alert':  148,
       'sdb':           149,
       'security':      130,
       'ssr':           137,
       'stream-id':     136,
       'timestamp':     68,
       'traceroute':    82,
       'ump':           152,
       'visa':          142,
       'zsu':           10
    }
    PRECED_MAP = {
        5: 'critical',
        3: 'flash',
        4: 'flash-override',
        2: 'immediate',
        6: 'internet',
        7: 'network',
        1: 'priority',
        0: 'routine'
    }
    OPER_MAP = {
        'bgp':          179,
        'chargen':      19,
        'cmd':          514,
        'daytime':      13,
        'discard':      9,
        'domain':       53,
        'echo':         7,
        'exec':         512,
        'finger':       79,
        'ftp':          21,
        'ftp-data':     20,
        'gopher':       70,
        'hostname':     101,
        'ident':        113,
        'irc':          194,
        'klogin':       543,
        'kshell':       544,
        'login':        513,
        'lpd':          515,
        'msrpc':        135,
        'nntp':         119,
        'onep-plain':   15001,
        'onep-tls':     15002,
        'pim-auto-rp':  496,
        'pop2':         109,
        'pop3':         110,
        'smtp':         25,
        'sunrpc':       111,
        'syslog':       514,
        'tacacs':       49,
        'talk':         517,
        'telnet':       23,
        'time':         37,
        'uucp':         540,
        'whois':        43,
        'www':          80,
       'biff':           512,
       'bootpc':         68,
       'bootps':         67,
       'discard':        9,
       'dnsix':          195,
       'domain':         53,
       'echo':           7,
       'isakmp':         500,
       'mobile-ip':      434,
       'nameserver':     42,
       'netbios-dgm':    138,
       'netbios-ns':     137,
       'netbios-ss':     139,
       'non500-isakmp':  4500,
       'ntp':            123,
       'pim-auto-rp':    496,
       'rip':            520,
       'ripv6':          21,
       'snmp':           161,
       'snmptrap':       162,
       'sunrpc':         111,
       'syslog':         514,
       'tacacs':         49,
       'talk':           517,
       'tftp':           69,
       'time':           37,
       'who':            513,
       'xdmcp':          177
    }

    cli_command = ['show access-lists',
                   'show access-lists {acl}']

    def cli(self, acl="", output=None):
        if output is None:
            if acl:
                cmd = self.cli_command[1].format(acl=acl)
            else:
                cmd = self.cli_command[0]
            # get output from device
            out = self.device.execute(cmd)
        else:
            out = output

        # initial return dictionary
        ret_dict = {}

        # initial regexp pattern
        # Extended IP access list Gi2/0/24#v4#33476254
        # FQDN IP access list FQDN_ACL_WEBAUTH_REDIRECT
        p_ip = re.compile(r'^(?P<acl_type>Extended|Standard|Role-based|FQDN) +IP +access +list[s]? '
                          r'+(?P<name>[\w\-\.#\/]+)( *\((?P<per_user>.*)\))?$')
        p_ip_1 = re.compile(r'^ip +access-list +extended +(?P<name>[\w\-'
                            r'\.#]+)( *\((?P<per_user>.*)\))?$')
        p_ipv6 = re.compile(r'^(?P<acl_type>IPv6 ?(Role-based|FQDN)?) +access +list +(?P<name>[\w\-\.#]+)'
                            r'( *\((?P<per_user>.*)\))?.*$')
        p_mac = re.compile(r'^(?P<acl_type>Extended) +MAC +access +list +(?P<name>[\w\-\.'
                           r']+)( *\((?P<per_user>.*)\))?$')


        # 10 permit 10.2.0.0, wildcard bits 0.0.255.255
        # 20 permit 10.2.0.0
        # 20 deny   any
        # 10 permit 10.196.7.7
        # 30 deny   any
        # permit 172.20.10.10
        # permit 10.66.12.12
        # 10 permit 172.31.0.2 (1168716 matches)
        # 10 permit 172.31.0.0, wildcard bits 0.0.255.255 (8353358 matches)
        # 10 deny   10.4.1.2 log (18 matches)
        p_ip_acl_standard = re.compile(r'^(?P<seq>\d+)? '
                                       r'?(?P<actions_forwarding>permit|deny) '
                                       r'+(?P<src>[\d\.]+|any)(?: (?P<log_before>log))?'
                                       r'(?:, +wildcard +bits +(?P<wildcard_bits>any|\S+))?'
                                       r'(?: (?P<log_after>log))?'
                                       r'(?: +\((?P<matched_packets>\d+|\S+)+ matches\))?$')

        # 10 permit ip host 10.3.3.3 host 10.5.5.34
        # 20 permit icmp any any
        # 30 permit ip host 10.34.2.2 host 10.2.54.2
        # 40 permit ip host 10.3.4.31 host 10.3.32.3 log
        # 30 deny tcp 10.55.0.0 0.0.0.255 192.168.220.0 0.0.0.255 eq www
        # 20 permit tcp host 10.16.2.2 eq www telnet 443 any precedence network ttl eq 255
        # 40 permit tcp any range ftp-data bgp any
        # 10 permit ip host 0.0.0.0 any
        # 20 permit ip 192.0.2.0 0.0.0.255 192.168.10.0 0.0.0.255
        # 30 deny tcp any any
        # 30 deny tcp 10.55.0.0 0.0.0.255 192.168.220.0 0.0.0.255 eq www
        # 10 permit ip any any(10031 matches)
        # 20 permit udp any host 10.4.1.1 eq 1985 (67 matches)
        # 10 permit tcp any any eq 443
        # 30 deny ip any any
        # 10 permit tcp 192.168.1.0 0.0.0.255 host 10.4.1.1 established log
        # 20 permit tcp host 10.16.2.2 eq www telnet 443 any precedence network ttl eq 255
        # 30 deny ip any any
        # 10 permit tcp any any eq www
        # 20 permit tcp any any eq 22
        # 30 permit icmp any any ttl-exceeded
        # 10 permit icmp any 10.120.194.64 0.0.0.63
        # 20 permit tcp any eq 443 10.120.194.64 0.0.0.63
        # 10 permit icmp echo-reply (19 matches)
        # 20 deny ip any host dynamic www.msft10.com

        p_ip_acl = re.compile(
            r'^(?P<seq>\d+) +(?P<actions_forwarding>permit|deny) +(?P<protocol>\w+) '
            r'+(?P<src>(?:any|host +\d+.\d+.\d+.\d+|\d+.\d+.\d+.\d+ +\d+.\d+.\d+.\d+)?)?'
            r'(?: +(?P<src_operator>eq|gt|lt|neq|range) '
            r'+(?P<src_port>.*?(?=(?: +any| +host +\d+.\d+.\d+.\d+| +\d+.\d+.\d+.\d+ +\d+.\d+.\d+.\d+)|$)))? '
            r'?(?P<dst>(?:any|host +\d+.\d+.\d+.\d+|\d+.\d+.\d+.\d+ +\d+.\d+.\d+.\d+|host dynamic +\S+))?'
            r'(?: +(?P<dst_operator>eq|gt|lt|neq|range) +(?P<dst_port>(?:\S?)+\S))?(?: '
            r'?(?P<msg_type>ttl-exceeded|unreachable|packet-too-big|echo-reply|echo|'
            r'router-advertisement|mld-query+))?(?P<left>.+)?$')

        # permit tcp host 2001: DB8: 1: : 32 eq bgp host 2001: DB8: 2: : 32 eq 11000 sequence 1
        # permit tcp host 2001: DB8: 1: : 32 eq telnet host 2001: DB8: 2: : 32 eq 11001 sequence 2
        # permit ipv6 host 2001:: 1 host 2001: 1: : 2 sequence 20
        # permit tcp any eq www 8443 host 2001: 2001:db8:4:: 2 sequence 30
        # permit 2001:db8:9:9::3 2001:db8:10:10::4 2001:db8:1:1::1 2001:db8:24:24::6 log sequence 80
        # permit udp any any eq domain sequence 10
        # permit esp any any dscp cs7 log sequence 20
        # deny ipv6 any any sequence 30
        # permit ipv6 2001: DB8: : / 64 any sequence 10
        # permit esp host 2001: DB8: 5: : 1 any sequence 20
        # permit tcp host 2001: DB8: 1: : 1 eq www any eq bgp sequence 30
        # permit udp any host 2001: DB8: 1: : 1 sequence 40
        # permit icmp (19 matches) sequence 10
        # deny icmp any any nd-na sequence 1930000
        # deny ipv6 any host dynamic *.atoz.msn.com sequence 4
        p_ipv6_acl = re.compile(
            r'^(?P<actions_forwarding>permit|deny) +(?P<protocol>ahp|esp|hbh'
            r'|icmp|ipv6|pcp|sctp|tcp|udp) ?(?P<src>(?:any|(?:\w+)?(?::(?:\w+)?)'
            r'{2,7}(?:\/\d+)|(?:host|(?:\w+)?(?::(?:\w+)?){2,7}) '
            r'(?:\w+)?(?::(?:\w+)?){2,7}))?(?: +(?P<src_operator>eq|gt|lt|neq|range)'
            r' +(?P<src_port>[\S ]+\S(?=(?: +any| +(?:\w+)?(?::(?:\w+)?){2,7}(?:\/\d+)'
            r'|(?: +host|(?:\w+)?(?::(?:\w+)?){2,7}) (?:\w+)?(?::(?:\w+)?){2,7}))))? '
            r'?(?P<dst>(?:any|(host dynamic +\S+)|(?:\w+)?(?::(?:\w+)?){2,7}(?:\/\d+)|'
            r'(?:host|(?:\w+)?(?::(?:\w+)?){2,7}) (?:\w+)?(?::(?:\w+)?){2,7}))?(?: '
            r'+(?P<dst_operator>eq|gt|lt|neq|range) +(?P<dst_port>(?:\w+ ?)'
            r'+\w+))?(?: +(?P<msg_type>ttl-exceeded|unreachable|packet-too-big|echo-reply|echo|'
            r'router-advertisement|nd-na|nd-ns|router-solicitation|redirect|mld-query+))?(?: +time-range +(?P<time_range_name>\S+)'
            r'(?: +\((?P<time_range_status>\w+)\))?)?(?P<left>.+)? +sequence +(?P<seq>\d+)$')

        p_mac_acl = re.compile(
            r'^(?P<actions_forwarding>(deny|permit)) +(?P<src>(host *)?[\w\.]+) '
            r'+(?P<dst>(host *)?[\w\.]+)( *(?P<left>.*))?$')

        # Role-based ACL ACEs can omit source/destination fields entirely.
        # Example: 10 permit icmp (5 matches)
        p_role_based_acl = re.compile(
            r'^(?P<seq>\d+) +(?P<actions_forwarding>permit|deny) +'
            r'(?P<protocol>\w+)(?: +\((?P<matched_packets>\d+) matches\))?$')
            
        # 70 permit ip object-group grt-interface-nets object-group grt-interface-nets
        # 90 permit esp object-group vpn-endpoints-dummydpd host 10.4.1.1 (14 matches)
        # 100 permit ahp object-group vpn-endpoints-dummydpd host 10.4.1.1
        # 110 permit udp object-group vpn-endpoints-dummydpd host 10.4.1.1 eq isakmp (122 matches)
        # 20 permit ip object-group GENIE any log-input
        # 10 deny ip any object-group GENIE log-input
        p_ip_object_group = re.compile(
            r'^(?P<seq>\d+) +(?P<actions_forwarding>permit|deny) +(?P<protocol>\w+) '
            r'+(?P<src>(?:any )?(?:object-group+)(?: '
            r'+\S+)?)(?: +(?P<src_operator>eq|gt|lt|neq|range) '
            r'+(?P<src_port>[\S ]+\S))? +(?P<dst>(?:host|object-group+)'
            r'(?: +\d+\.\d+\.\d+\.\d+)?(?: [a-zA-Z\-]*(?!.*[eq])+)?)?(?: +(?P<dst_operator>eq|gt|lt|neq|range) '
            r'+(?P<dst_port>(?:\S?)+))?(?: +(?P<msg_type>ttl-exceeded|unreachable|packet-too-big|echo-reply|echo|'
            r'router-advertisement|mld-query+))?(?P<left>.+)?$')

        acl_dict = {}
        for line in out.splitlines():
            line = line.strip()

            # Extended IP access list acl_name
            # Standard IP access list 1
            m_ip = p_ip.match(line)
            # ip access-list extended mylist2
            m_ip_1 = p_ip_1.match(line)
            # IPv6 access list preauth_v6 (per-user)
            m_ipv6 = p_ipv6.match(line)
            # Extended MAC access list mac_acl
            m_mac = p_mac.match(line)
            if m_ip or m_ip_1:
                if m_ip:
                    m = m_ip
                else:
                    m = m_ip_1
                acl_type = 'ipv4-acl-type'
            elif m_ipv6:
                m = m_ipv6
                acl_type = 'ipv6-acl-type'
            elif m_mac:
                m = m_mac
                acl_type = 'eth-acl-type'
            else:
                m = None

            if m:
                group = m.groupdict()

                acl_dict = ret_dict.setdefault(group['name'], {})
                acl_dict['name'] = group['name']
                acl_dict['type'] = acl_type
                acl_dict['acl_type'] = group['acl_type'].lower()
                acl_dict.setdefault('per_user', True) if group['per_user'] else None
                continue

            if acl_dict.get('acl_type') == 'role-based':
                # Match role-based ACEs: sequence, action, protocol, and optional hit count.
                m_role = p_role_based_acl.match(line)
                # Preserve the established ACL parsing for role-based ACEs
                # that already match the general IPv4 ACE pattern.
                if m_role and not p_ip_acl.match(line):
                    group = m_role.groupdict()
                    seq_dict = acl_dict.setdefault('aces', {}).setdefault(
                        group['seq'], {})
                    seq_dict['name'] = group['seq']
                    seq_dict.setdefault('actions', {}).setdefault(
                        'forwarding', group['actions_forwarding'])
                    seq_dict.setdefault('matches', {}).setdefault(
                        'l3', {}).setdefault('ipv4', {}).setdefault(
                            'protocol', group['protocol'])
                    if group['matched_packets'] is not None:
                        seq_dict.setdefault('statistics', {}).update(
                            {'matched_packets': group['matched_packets']})
                    continue

            # permit 172.20.10.10
            # 10 permit 10.2.0.0, wildcard bits 0.0.255.255
            # 20 permit 10.2.0.0
            # 30 deny   any
            # 10 permit 172.31.0.2 (1168716 matches)
            # 10 permit 172.31.0.0, wildcard bits 0.0.255.255 (8353358 matches)
            m = p_ip_acl_standard.match(line)

            if m:
                group = m.groupdict()
                
                seq = group['seq']
                if seq == None:
                    seq = int(sorted(acl_dict.get('aces', {'0': 'dummy'}).keys())[-1]) + 10
                seq_dict = acl_dict.setdefault('aces', {}).setdefault(str(seq), {})
                seq_dict['name'] = str(seq)

                # store values
                actions_forwarding = group['actions_forwarding']
                src = group['src']
                protocol = 'ipv4'

                # actions
                seq_dict.setdefault('actions', {}).setdefault('forwarding', actions_forwarding)

                # l3 dict
                if group['wildcard_bits'] and 'wildcard_bits' in group:  
                    source_ipv4_network = group['src'] + ' ' + group['wildcard_bits']
                else:
                    if group['src'] == 'any':
                        source_ipv4_network = group['src']
                    else:
                        source_ipv4_network = group['src'] + ' ' + '0.0.0.0'

                if protocol is ('ipv4' or 'ipv6'):
                    protocol_name = protocol
                else:
                    if acl_dict['type'] == 'ipv6-acl-type':
                        protocol_name = 'ipv6'
                    else:
                        protocol_name = 'ipv4'

                l3_dict = seq_dict.setdefault('matches', {}).setdefault('l3', {}).setdefault(protocol_name, {})
                l3_dict['protocol'] = protocol
                l3_dict.setdefault('source_network', {}).setdefault(
                    source_ipv4_network, {}).setdefault('source_network', source_ipv4_network)

                if group['matched_packets']:
                    stats_dict = seq_dict.setdefault('statistics', {})
                    stats_dict.update(
                        {'matched_packets': group['matched_packets']})

                # Optional keys
                # actions
                log = group['log_before'] or group['log_after']
                seq_dict.setdefault('actions', {}) \
                    .setdefault('forwarding', actions_forwarding)

                if log:
                    seq_dict['actions']['logging'] = 'log-syslog'

                continue

            # 10 permit ip any any (10031 matches)
            # 10 permit tcp any any eq 443
            # 30 deny ip any any
            # 10 permit tcp 192.168.1.0 0.0.0.255 host 10.4.1.1 established log
            # 20 permit tcp host 10.16.2.2 eq www telnet 443 any precedence network ttl eq 255
            # 30 deny tcp 10.55.0.0 0.0.0.255 192.168.220.0 0.0.0.255 eq www
            # 40 permit tcp any range ftp-data bgp any
            # 10 permit icmp echo-reply (19 matches)
            m_v4 = p_ip_acl.match(line)

            # permit ipv6 host 2001::1 host 2001:1::2 sequence 20
            # permit udp any any eq domain sequence 10
            # permit esp any any dscp cs7 log sequence 60
            # permit icmp (19 matches) sequence 10
            m_v6 = p_ipv6_acl.match(line)
            m_object_group = p_ip_object_group.match(line) 
            m = m_object_group if m_object_group else m_v4 if m_v4 else m_v6
            if m:
                group = m.groupdict()
                seq_dict = acl_dict.setdefault('aces', {}).setdefault(group['seq'], {})
                seq_dict['name'] = group['seq']
                # store values
                protocol = group['protocol']
                protocol = 'ipv4' if protocol == 'ip' else protocol
                actions_forwarding = group['actions_forwarding']
                src = group['src'] if group['src'] else group.get('src1', None)
                dst = group.get('dst', None)

                if src:
                    src = src.strip()

                if dst:
                    dst = dst.strip()
                # optional keys
                src_operator = group['src_operator']
                src_port = group['src_port']
                left = str(group['left'])

                # actions
                seq_dict.setdefault('actions', {})\
                    .setdefault('forwarding', actions_forwarding)
                seq_dict['actions']['logging'] = 'log-syslog' if 'log' in left else 'log-none'

                # time-range information
                if group.get('time_range_name'):
                    time_range_dict = seq_dict.setdefault('time_range', {})
                    time_range_dict['name'] = group['time_range_name']
                    if group.get('time_range_status'):
                        time_range_dict['status'] = group['time_range_status']

                # statistics
                if ' matches' in left:
                    seq_dict.setdefault('statistics', {})\
                        .setdefault('matched_packets',
                            int(re.search(r'\((\d+) +matches\)', left).groups()[0]))

                # l3 dict
                if protocol is ('ipv4' or 'ipv6'):
                    protocol_name = protocol
                else:
                    if acl_dict['type'] == 'ipv6-acl-type':
                        protocol_name = 'ipv6'
                    else:
                        protocol_name = 'ipv4'

                l3_dict = seq_dict.setdefault('matches', {}).setdefault('l3', {})\
                    .setdefault(protocol_name, {})
                l3_dict['protocol'] = protocol
                if src:
                    l3_dict.setdefault('source_network', {}).setdefault(
                            src, {}).setdefault('source_network', src)
                if dst:
                    l3_dict.setdefault('destination_network', {}).setdefault(
                            dst, {}).setdefault('destination_network', dst)

                l3_dict.setdefault('dscp', re.search(r'dscp +(\w+)', left).groups()[0])\
                    if 'dscp' in left else None

                if 'ttl' in left:
                    ttl_group = re.search(r'ttl +(\w+) +(\d+)', left)
                    if ttl_group:
                        l3_dict['ttl_operator'] = ttl_group.groups()[0]
                        l3_dict['ttl'] = int(ttl_group.groups()[1])

                if 'precedence' in left:
                    prec = re.search(r'precedence +(\w+)', left).groups()[0]
                    if prec.isdigit():
                        l3_dict['precedence_code'] = int(prec)
                        try:
                            l3_dict['precedence'] = self.PRECED_MAP[prec]
                        except Exception:
                            pass
                    else:
                        l3_dict['precedence'] = prec

                # l4_dict
                l4_dict = seq_dict.setdefault('matches', {}).setdefault('l4', {})\
                    .setdefault(protocol, {})
                if 'options' in left:
                    options_name = re.search(r'options +(\w+)', left).groups()[0]
                    if not options_name.isdigit():
                        try:
                            l4_dict['options'] = self.OPT_MAP[options_name]
                        except Exception:
                            pass
                        l4_dict['options_name'] = options_name
                    else:
                        l4_dict['options'] = options_name

                l4_dict['established'] = True \
                    if 'established' in left else False
                    
                if group['msg_type']:
                    l4_dict['msg_type'] = group['msg_type']
                    
                # source_port operator
                if src_port and src_operator:
                    if 'range' not in src_operator:
                        l4_dict.setdefault('source_port', {}).setdefault('operator', {})\
                            .setdefault('operator', src_operator)
                        l4_dict.setdefault('source_port', {}).setdefault('operator', {})\
                            .setdefault('port', src_port)
                    else:
                        lower_port = src_port.split()[0]
                        upper_port = src_port.split()[1]
                        if not lower_port.isdigit():
                            try:
                                lower_port = self.OPER_MAP[lower_port]
                            except Exception:
                                pass
                        else:
                            lower_port = int(lower_port)
                        if not upper_port.isdigit():
                            try:
                                upper_port = self.OPER_MAP[upper_port]
                            except Exception:
                                pass
                        else:
                            upper_port = int(upper_port)
                        l4_dict.setdefault('source_port', {}).setdefault('range', {})\
                            .setdefault('lower_port', lower_port)
                        l4_dict.setdefault('source_port', {}).setdefault('range', {})\
                            .setdefault('upper_port', upper_port)

                # destination_port operator
                if group['dst_operator']:
                    dst_port = group['dst_port'].split()
                    if len(dst_port) == 1 and 'range' not in group:
                        val1 = group['dst_port']
                        if val1.isdigit():
                            val1 = int(val1)
                        else:
                            try:
                                val1 = self.OPER_MAP[val1]
                            except Exception:
                                pass
                        l4_dict_operator = l4_dict.setdefault('destination_port', {}).setdefault('operator', {})
                        l4_dst_dict = l4_dict_operator.setdefault('operator', group['dst_operator'])
                        l4_dict_port = l4_dict.setdefault('destination_port', {}).setdefault('operator', {})
                        l4_dict_port_val1 = l4_dict_port.setdefault('port', val1)

                    else:  
                        val1 = group['dst_port'].split()[0]
                        val2 = group['dst_port'].split()[1]
                        if '(' in val2:
                            val2 = val2.strip('(')
                        if val1.isdigit():
                            val1 = int(val1)
                        else:
                            try:
                                val1 = self.OPER_MAP[val1]
                            except Exception:
                                pass
                        if val2 and val2.isdigit():
                            val2 = int(val2)
                        elif val2:
                            try:
                                val2 = self.OPER_MAP[val2]
                            except Exception:
                                pass
                        
                        l4_dict_operator_lower = l4_dict.setdefault('destination_port', {}).setdefault('range', {})
                        l4_dst_dict_lower = l4_dict_operator_lower.setdefault('lower_port', val1)
                        l4_dict_port_upper = l4_dict.setdefault('destination_port', {}).setdefault('range', {})
                        l4_dst_dict_upper = l4_dict_port_upper.setdefault('upper_port', val2)

                # icmp type and code
                if protocol == 'icmp':
                    code_group = re.search(r'^(\d+) +(\d+)', left.strip())
                    if code_group:
                        l4_dict['type'] = int(code_group.groups()[0])
                        l4_dict['code'] = int(code_group.groups()[1])
                continue

            # deny   any any vlan 10
            # permit host aaaa.aaff.5555 host bbbb.bbff.7777 aarp
            m = p_mac_acl.match(line)
            if m:
                group = m.groupdict()
                seq = int(sorted(acl_dict.get('aces', {'0': 'dummy'}).keys())[-1]) + 10
                seq_dict = acl_dict.setdefault('aces', {}).setdefault(str(seq), {})
                seq_dict['name'] = str(seq)
                # store values
                actions_forwarding = group['actions_forwarding']
                src = group['src']
                dst = group['dst']
                src = src.strip()
                dst = dst.strip()
                left = str(group['left'])

                # actions
                seq_dict.setdefault('actions', {})\
                    .setdefault('forwarding', actions_forwarding)
                seq_dict['actions']['logging'] = 'log-syslog' if 'log' in left else 'log-none'

                # l2_dict
                l2_dict = seq_dict.setdefault('matches', {}).setdefault('l2', {})\
                    .setdefault('eth', {})
                l2_dict['destination_mac_address'] = dst
                l2_dict['source_mac_address'] = src

                if 'cos' in left:
                    l2_dict.setdefault('cos',
                            int(re.search(r'cos +(\d+)', left).groups()[0]))
                    # remove the cos from left
                    left = re.sub(r'cos +\d+', '', left)

                if 'vlan' in left:
                    l2_dict.setdefault('vlan',
                            int(re.search(r'vlan +(\d+)', left).groups()[0]))
                    # remove the vlan from left
                    left = re.sub(r'vlan +\d+', '', left)

                if 'protocol-family' in left:
                    l2_dict.setdefault('protocol_family',
                            re.search(r'protocol\-family +(\w+)', left).groups()[0])
                    # remove the protocol-family from left
                    left = re.sub(r'protocol\-family +\w+', '', left)

                if 'lsap' in left:
                    l2_dict.setdefault('lsap',
                            re.search(r'lsap +(\w+ +\w+)', left).groups()[0])
                    # remove the lsap from left
                    left = re.sub(r'lsap +\w+ +\w+', '', left)
                left = left.strip()
                if left:
                    l2_dict['ether_type'] = left
                    
        return ret_dict


class ShowIpAccessLists(ShowAccessLists, ShowAccessListsSchema):
    """Parser for show ip access-lists
                  show ip access-lists <acl>"""

    cli_command = ['show ip access-lists',
                   'show ip access-lists {acl}']

    def cli(self, acl='', output=None):
        # Build command
        if output is None:
            if acl:
                cmd = self.cli_command[1].format(acl=acl)
            else:
                cmd = self.cli_command[0]
            show_output = self.device.execute(cmd)
        else:
            show_output = output

        # Call super
        return super().cli(output=show_output)

class ShowIpv6AccessLists(ShowAccessLists, ShowAccessListsSchema):
    """Parser for show ipv6 access-lists
                  show ipv6 access-lists <acl>"""

    cli_command = ['show ipv6 access-list',
                   'show ipv6 access-list {acl}']

    def cli(self, acl='', output=None):
        # Build command
        if output is None:
            if acl:
                cmd = self.cli_command[1].format(acl=acl)
            else:
                cmd = self.cli_command[0]
            show_output = self.device.execute(cmd)
        else:
            show_output = output

        return super().cli(output=show_output)

class ShowIpAccessListDumpReflexiveSchema(MetaParser):
    """show ip access-list <reflect_acl_name> dump-reflexive """
    schema = {
        'source': {
            Any():{
                Optional('timeleft'): int,
                Optional('matchcount'): int,
                Optional('protocol'): str,
                'reflex_error': int,
                'evaluate_error': int,
                'name': {
                    Any(): {
                        'acl_type': {
                            Any(): {
                                'direction': {
                                    Any(): {
                                        'sport_dport': str,
                                        'interface_num': str,
                                        'threshold_count': int,
                                        'active': str
                                            }
                                        }
                                    }
                                }
                            }
                        }
                    }
                }
            }

class ShowIpAccessListDumpReflexive(ShowIpAccessListDumpReflexiveSchema):
    """Parser for show ip access-list <reflect_acl_name> dump-reflexive """

    cli_command = "show ip access-lists {reflect_acl_name} dump-reflexive"

    def cli(self, reflect_acl_name="", output=None):
        if output is None:
            cmd = self.cli_command.format(reflect_acl_name=reflect_acl_name)
            output = self.device.execute(cmd)

        # initial return dictionary
        ret_dict = {}

        # permit tcp host 80.0.0.15 eq www host 70.0.0.15 eq 2015 (time left 99)
        # permit udp host 80.0.1.3 eq 4003 host 70.0.1.3 eq 3003 (201 matches) (time left 56)
        p1 = re.compile(
            r'^(?P<seqnum>\d+)? ?(?P<actions_forwarding>permit|deny) +(?P<protocol>\w+) '
            r'+(?P<src>(?:any|host +\d+.\d+.\d+.\d+|\d+.\d+.\d+.\d+ +\d+.\d+.\d+.\d+)?)?(?: '
            r'+(?P<src_operator>eq|gt|lt|neq|range) +(?P<src_port>.*?(?=(?: +any| +host +\d+.\d+.\d+.\d+| +\d+.\d+.\d+.\d+ +\d+.\d+.\d+.\d+)|$)))? '
            r'?(?P<dst>(?:any|host +\d+.\d+.\d+.\d+|\d+.\d+.\d+.\d+ +\d+.\d+.\d+.\d+)?)?(?: +(?P<dst_operator>eq|gt|lt|neq|range) '
            r'+(?P<dst_port>(?:\S?)+\S))?(?: ?(?P<msg_type>ttl-exceeded|unreachable|packet-too-big|echo-reply|echo|router-advertisement|mld-query+))? '
            r'?(\((?P<matchcount>\d+) (matches|match)\))? ?(\(time left (?P<timeleft>\d+)\))? ?(?P<left>.+)?$')

        # Name : R101  Interface Num : 181 (Vlan3110)  Direction : IN  sport/dport : 2015/80 Type : REFLECT  Threshold Count : 8  Active : Y
        p2 = re.compile(
            r'^(?P<name>[\w\s]+): +(?P<value1>[\w\s]+)  +(?P<interface_num>[\w\s]+): +(?P<value2>[\.\)\(\w\s\-\/\ \\]+)  +(?P<direction>[\w\s]+): +(?P<value3>[\w\s]+) +(?P<sport_dport>[\w\s\/]+): +(?P<value4>[\w\s\/]+) +(?P<acl_type>[\w\s]+): +(?P<value5>[\w]+) +(?P<threshold_count>[\w\s+]+): +(?P<value6>[\d]+) +(?P<active>[\w\s]+): +(?P<value7>[\w\s]+)$')

        # Reflex Error Count:0
        # Evaluate Error Count:0
        p3 = re.compile(r'^(?P<pattern8>[\w\s+]+):+(?P<value8>\d+)$')

        for line in output.splitlines():
            line = line.strip()

            # permit udp host 80.0.1.96 eq 4096 host 70.0.1.96 eq 3096 (time left 88)
            # Name : R11  Interface Num : 181 (Vlan3110)  Direction : IN  sport/dport : 3096/4096 Type : REFLECT  Threshold Count : 0  Active : Y
            # Reflex Error Count:0
            # Evaluate Error Count:0
            m = p1.match(line)
            if m:
                group = m.groupdict()
                if re.search(r'(permit)', line):
                    source = group['src']
                    if 'host' in source:
                        source1=source.split()
                        cli_dict = ret_dict.setdefault('source', {}).setdefault(source1[-1], {})
                        cli_dict['protocol'] = group['protocol']
                    else:
                        cli_dict = ret_dict.setdefault('source', {}).setdefault(source, {})
                        cli_dict['protocol'] = group['protocol']

                    if re.search(r'(time left)', line):
                        cli_dict['timeleft'] = int(group['timeleft'])
                        continue

                    if re.search(r'(match|matches)', line):
                        cli_dict['matchcount'] = int(group['matchcount'])
                        continue
            # Name : R11  Interface Num : 181 (Vlan3110)  Direction : IN  sport/dport : 3096/4096 Type : REFLECT  Threshold Count : 0  Active : Y
            m = p2.match(line)
            if m:
                group = m.groupdict()
                if re.search(r'(Name)', group['name']):
                    name = group['value1']
                if re.search(r'(Type)', group['acl_type']):
                    acl_type = group['value5']
                if re.search(r'(Direction)', group['direction']):
                    direction = group['value3']
                if group['name'] and group['acl_type'] and group['direction']:
                    dir_dict = cli_dict.setdefault('name', {}). \
                                setdefault(name, {}). \
                                setdefault('acl_type', {}). \
                                setdefault(acl_type, {}). \
                                setdefault('direction', {}). \
                                setdefault(direction, {})
                    if group['sport_dport'] and group['threshold_count'] and group['active'] and group['interface_num']:
                        dir_dict.update(
                            {"sport_dport" : group['value4'], "threshold_count" : int(group['value6']), "active" : group['value7'], "interface_num" : group["value2"]})
                        continue

            # Reflex Error Count:0
            # Evaluate Error Count:0
            m = p3.match(line)
            if m:
                group = m.groupdict()
                if re.search(r'(Reflex +Error +Count)', group['pattern8']):
                    cli_dict['reflex_error'] = int(group['value8'])
                    continue

                elif re.search(r'(Evaluate +Error +Count)', group['pattern8']):
                    cli_dict['evaluate_error'] = int(group['value8'])
                    continue

        return ret_dict


class ShowPlatformSoftwareFedSwitchActiveAclSchema(MetaParser):
    """Schema for show platform software fed switch active acl counters hardware | include Ingress IPv4 Forward"""

    schema = {
        'ingress_ipv4': {
            'asic_value': str,
            'counter': int
        },
        'cpu': {
            'asic_value': str,
            'counter': int
        }
    }

class ShowPlatformSoftwareFedSwitchActiveAcl(ShowPlatformSoftwareFedSwitchActiveAclSchema):
    """Parser for show platform software fed switch active acl counters hardware | include Ingress IPv4 Forward"""

    cli_command = 'show platform software fed switch active acl counters hardware | include Ingress IPv4 Forward'

    def cli(self, output=None):
        if output is None:
            output = self.device.execute(self.cli_command)

        # Ingress IPv4 Forward             (0xb5000003):  2686698 frames
        p1 = re.compile(r"^Ingress\s+IPv4\s+Forward\s+\((?P<asic_value>\S+)\):\s+(?P<counter>\d+)\s+frames$")
        
        # Ingress IPv4 Forward from CPU    (0xe5000004):          10 frames
        p2 = re.compile(r"^Ingress\s+IPv4\s+Forward\s+from\s+CPU\s+\((?P<asic_value>\S+)\):\s+(?P<counter>\d+)\s+frames$")

        ret_dict = {}

        for line in output.splitlines():
            line = line.strip()
            
            # Ingress IPv4 Forward             (0xb5000003):  2686665498 frames
            m= p1.match(line)
            if m:
                dict_val = m.groupdict()
                ingress_ipv4 = ret_dict.setdefault('ingress_ipv4', {})
                ingress_ipv4['asic_value'] = dict_val['asic_value']
                ingress_ipv4['counter'] = int(dict_val['counter'])
                continue

            # Ingress IPv4 Forward from CPU    (0xe5000004):           0 frames
            m= p2.match(line)
            if m:
                dict_val = m.groupdict()
                ingress_ipv4 = ret_dict.setdefault('cpu', {})
                ingress_ipv4['asic_value'] = dict_val['asic_value']
                ingress_ipv4['counter'] = int(dict_val['counter'])
                continue

        return ret_dict

class ShowObjectGroupNameSchema(MetaParser):
    """Schema for show object-group name {group_name}"""
    schema = {
        'object_group': {
            Any(): {
                Optional('host_address'): ListOf(str),
                Optional('services'): ListOf(str)
            }     
        }        
    }


class ShowObjectGroupName(ShowObjectGroupNameSchema):
    """Parser for show object-group name {group_name}"""

    cli_command = 'show object-group name {group_name}'

    def cli(self, group_name, output=None):
        if output is None:          
            out = self.device.execute(self.cli_command.format(group_name=group_name))
        else:
            out = output
       
        ret_dict = {}       
        
        # V6-Network object group v6-net1
        # V6-Service object group v6-serv1
        p1 = re.compile(r'^(?P<object_group>[\w\-]+)\s+object\s+group\s+(?:(?P<group_name>[\w\-]+))?$')

        # Ipv6
        # ipv4
        # tcp-udp
        # sctp        
        p2 = re.compile(r'^(?P<services>\S+)$')

        # host 2040:1::3
        p3 = re.compile(r'^host\s+(?P<address>[\w\:]+)$')

        for line in out.splitlines():
            line = line.strip()

            # V6-Network object group v6-net1
            # V6-Service object group v6-serv1
            m = p1.match(line)
            if m:
                group = m.groupdict()              
                group_dict = ret_dict.setdefault('object_group', {}).setdefault(group['object_group'], {})                  
                continue            
            
            # ipv6
            # ipv4
            # tcp-udp
            # sctp
            m = p2.match(line)
            if m:
                group = m.groupdict()
                proto_dict = group_dict.setdefault('services', [])
                proto_dict.append(group['services'])
                continue

            # host 2040:1::3
            m = p3.match(line)
            if m:
                group = m.groupdict()
                host_dict = group_dict.setdefault('host_address', [])
                host_dict.append(group['address'])          
                continue

        return ret_dict

# =============================================
# Schema for 'show platform software fed switch active acl'
# =============================================

class ShowPlatformSoftwareFedSwitchAclSchema(MetaParser):
    """Schema for show platform software fed switch active acl"""
    schema = {
              'interface': str,
              'mac': str,
              'policy_handle': str,
              'policy_name': str,
              'id': int,
              'protocol': str,
              'feature': str,
              'number_of_acls': int,
              'acl_number': int,
              'acl_handle': str,
              'acl_flags': str,
              'number_of_aces': int,
              'ace_handle': str,
          }

# =============================================
# Parser for 'show platform software fed switch active acl'
# =============================================

class ShowPlatformSoftwareFedSwitchAcl(ShowPlatformSoftwareFedSwitchAclSchema):
    """Parser for show platform software fed switch active acl"""
    cli_command = [
                    'show platform software fed {switch} {mode} acl',
                    'show platform software fed {mode} acl',
                    ]

    def cli(self, mode="active", switch=None, output=None):
        if output is None:
            if switch:
                cmd = self.cli_command[0].format(mode=mode, switch=switch)
            else:
                cmd = self.cli_command[1].format(mode=mode)
                
            output = self.device.execute(cmd) 
        
        ret_dict = {}
                
        #INTERFACE: Port-channel2.200
        p1 = re.compile(r'INTERFACE:\s+(?P<interface>\S+)')
        
        #MAC 0000.0000.0000
        p2 = re.compile(r'MAC\s+(?P<mac>\S+)')
        
        #Policy handle       : 0x6400024c
        p3 = re.compile(r'Policy handle\s+:\s+(?P<policy_handle>\S+)')
        
        #Policy name         : epc_class_match_any_MAC_test3
        p4 = re.compile(r'Policy name\s+:\s+(?P<policy_name>.+)')
        
        #ID                  : 4894880
        p5 = re.compile(r'ID\s+:\s+(?P<id>\d+)')
        
        #Protocol            : [1] MAC
        p6 = re.compile(r'Protocol\s+:\s+\[(?P<protocol>\d+)\]\s+(?P<protocol_name>\S+)')
        
        #Feature             : [139] AAL_FEATURE_EPC_RACL
        p7 = re.compile(r'Feature\s+:\s+\[(?P<feature>\d+)\]\s+(?P<feature_name>\S+)')
        
        #Number of ACLs      : 1
        p8 = re.compile(r'Number of ACLs\s+:\s+(?P<number_of_acls>\d+)')
        
        #Acl number          : 1
        p9 = re.compile(r'Acl number\s+:\s+(?P<acl_number>\d+)')
        
        #Acl handle          : 0x2b00028f
        p10 = re.compile(r'Acl handle\s+:\s+(?P<acl_handle>\S+)')
        
        #Acl flags           : 0x00000000
        p11 = re.compile(r'Acl flags\s+:\s+(?P<acl_flags>\S+)')
        
        #Number of ACEs      : 1
        p12 = re.compile(r'Number of ACEs\s+:\s+(?P<number_of_aces>\d+)')
        
        #Ace handle [1]      : 0x710003fa
        p13 = re.compile(r'Ace handle \[(?P<index>\d+)\]\s+:\s+(?P<ace_handle>\S+)')

        for line in output.splitlines():
            line = line.strip()
            
            #INTERFACE: Port-channel2.200
            m = p1.match(line)
            if m:                
                group = m.groupdict()
                ret_dict['interface'] = group['interface']                                            
                continue
                
            #MAC 0000.0000.0000
            m = p2.match(line)
            if m:
                group = m.groupdict()
                ret_dict['mac'] = group['mac']
                continue
                
            #Policy handle       : 0x6400024c
            m = p3.match(line)
            if m:
                group = m.groupdict()
                ret_dict['policy_handle'] = group['policy_handle']
                continue
                
            #Policy name         : epc_class_match_any_MAC_test3
            m = p4.match(line)
            if m:
                group = m.groupdict()
                ret_dict['policy_name'] = group['policy_name']
                continue
                
            #ID                  : 4894880
            m = p5.match(line)
            if m:
                group = m.groupdict()
                ret_dict['id'] = int(group['id'])
                continue
                
            #Protocol            : [1] MAC
            m = p6.match(line)
            if m:
                group = m.groupdict()
                ret_dict['protocol'] = group['protocol_name']
                continue
                
            #Feature             : [139] AAL_FEATURE_EPC_RACL
            m = p7.match(line)
            if m:
                group = m.groupdict()
                ret_dict['feature'] = group['feature_name']
                continue
                
            #Number of ACLs      : 1
            m = p8.match(line)
            if m:
                group = m.groupdict()
                ret_dict['number_of_acls'] = int(group['number_of_acls'])
                continue
                
            #Acl number          : 1
            m = p9.match(line)
            if m:
                group = m.groupdict()
                ret_dict['acl_number'] = int(group['acl_number'])
                continue
                
            #Acl handle          : 0x2b00028f
            m = p10.match(line)
            if m:
                group = m.groupdict()
                ret_dict['acl_handle'] = group['acl_handle']
                continue
                
            #Acl flags           : 0x00000000
            m = p11.match(line)
            if m:
                group = m.groupdict()
                ret_dict['acl_flags'] = group['acl_flags']
                continue
                
            #Number of ACEs      : 1
            m = p12.match(line)
            if m:
                group = m.groupdict()
                ret_dict['number_of_aces'] = int(group['number_of_aces'])
                continue
                
            #Ace handle [1]      : 0x710003fa
            m = p13.match(line)
            if m:
                group = m.groupdict()
                ret_dict['ace_handle'] = group['ace_handle']
                continue

        return ret_dict

class ShowAccessListFqdnClientSchema(MetaParser):
    """Schema for show access-list fqdn client"""
    schema = {
        'fqdn': {
            Any(): {
                Optional('ip_version'): str,
                'acl_clients': int,
                'clients': {
                    Any(): {
                        'acl': str,
                        'ace': int,
                        'position': str,
                        'next_resolved_ace_seq': int,
                    }
                }
            }
        }
    }

class ShowAccessListFqdnClient(ShowAccessListFqdnClientSchema):
    """Parser for show access-list fqdn client"""

    cli_command = 'show access-list fqdn client'

    def cli(self, output=None):
        if output is None:
            output = self.device.execute(self.cli_command)

        ret_dict = {}

        # FQDN www.msft10.com, 2 ACL client(s)
        p1 = re.compile(r'^FQDN\s+(?P<fqdn>\S+),\s+(?P<acl_clients>\d+)\s+ACL\s+client\(s\)$')

        # ACL:                   FQDN_ACL_WEBAUTH_REDIRECT
        p2 = re.compile(r'^ACL:\s+(?P<acl>\S+)$')

        # ACE:                   20
        p3 = re.compile(r'^ACE:\s+(?P<ace>\d+)$')

        # Position:              destination
        p4 = re.compile(r'^Position:\s+(?P<position>\S+)$')

        # Next resolved ACE seq: 200000
        p5 = re.compile(r'^Next\s+resolved\s+ACE\s+seq:\s+(?P<next_resolved_ace_seq>\d+)$')

        # IPv4:*.atoz.msn.com - 1 ACL client(s)
        # IPv6:www.ab.*.*.*.test.com - 1 ACL client(s)
        p6 = re.compile(r'^(?P<ip_version>IPv4|IPv6):(?P<fqdn>\S+)\s+-\s+(?P<acl_clients>\d+)\s+ACL\s+client\(s\)$')

        client_index = 0

        for line in output.splitlines():
            line = line.strip()

            # FQDN www.msft10.com, 2 ACL client(s)
            m = p1.match(line)
            if m:
                group = m.groupdict()
                fqdn_dict = ret_dict.setdefault('fqdn', {}).setdefault(group['fqdn'], {})
                fqdn_dict['acl_clients'] = int(group['acl_clients'])
                client_index = 0
                continue

            # ACL:                   FQDN_ACL_WEBAUTH_REDIRECT
            m = p2.match(line)
            if m:
                group = m.groupdict()
                client_index += 1
                client_dict = fqdn_dict.setdefault('clients', {}).setdefault(client_index, {})
                client_dict['acl'] = group['acl']
                continue

            # ACE:                   20
            m = p3.match(line)
            if m:
                group = m.groupdict()
                client_dict['ace'] = int(group['ace'])
                continue

            # Position:              destination
            m = p4.match(line)
            if m:
                group = m.groupdict()
                client_dict['position'] = group['position']
                continue

            # Next resolved ACE seq: 200000
            m = p5.match(line)
            if m:
                group = m.groupdict()
                client_dict['next_resolved_ace_seq'] = int(group['next_resolved_ace_seq'])
                continue

            # IPv4:*.atoz.msn.com - 1 ACL client(s)
            # IPv6:www.ab.*.*.*.test.com - 1 ACL client(s)
            m = p6.match(line)
            if m:
                group = m.groupdict()
                fqdn_dict = ret_dict.setdefault('fqdn', {}).setdefault(group['fqdn'], {})
                fqdn_dict['ip_version'] = group['ip_version']
                fqdn_dict['acl_clients'] = int(group['acl_clients'])
                client_index = 0
                continue
            
        return ret_dict

class ShowPlatformSoftwareFedActiveAclPolicySchema(MetaParser):
    """Schema for show platform software fed <mode> acl policy"""

    schema = {
        'interfaces': {
            Any(): {   # Interface name
                'mac': str,
                'directions': {
                    Any(): {   # ingress / egress
                        'protocols': {
                            Any(): {   # mac / ipv4 / ipv6
                                'policy': {
                                    'policy_name': str,
                                    'policy_handle': str,
                                    'policy_intf_handle': str,
                                    'id': int,
                                    'protocol': str,
                                    'feature': str,
                                    'number_of_acls': int,
                                    'number_of_vmrs': int,
                                    'acls': {
                                        Any(): {   # ACL number (string)
                                            'acl_handle': str,
                                            'acl_flags': str,
                                            'number_of_aces': int,
                                            'aces': {
                                                Any(): {   # ACE index (string)
                                                    'ace_handle': str
                                                }
                                            }
                                        }
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }


class ShowPlatformSoftwareFedActiveAclPolicy(ShowPlatformSoftwareFedActiveAclPolicySchema):
    """Parser for show platform software fed <mode> acl policy"""

    cli_command = [
        'show platform software fed {mode} acl policy',
    ]

    def cli(self, mode="active", output=None):
        if output is None:
            cmd = self.cli_command[0].format(mode=mode)
            output = self.device.execute(cmd)

        ret_dict = {}

        # ---------------- Context trackers ----------------
        current_intf = None
        current_direction = None
        current_protocol = None
        current_acl = None

        # ---------------- Regex definitions ----------------
        # INTERFACE: TenGigabitEthernet1/0/1
        p0 = re.compile(r'^INTERFACE:\s+(?P<interface>\S+)')

        # MAC 0000.0000.0000
        p1 = re.compile(r'^MAC\s+(?P<mac>\S+)')

        # Direction:  Input
        # Direction:  Output
        p2 = re.compile(r'^Direction:\s+(?P<direction>Input|Output)')

        # Protocol Type:MAC
        # Protocol Type:IPv4
        # Protocol Type:IPv6
        p3 = re.compile(r'^Protocol Type:(?P<protocol>\S+)')

        # Policy Intface Handle: 0xee0000b5
        p4 = re.compile(r'^Policy Intface Handle:\s+(?P<policy_intf_handle>\S+)')

        # Policy handle       : 0x8c0000ad
        p5 = re.compile(r'^Policy handle\s+:\s+(?P<policy_handle>\S+)')

        # Policy name         : pacl1
        p6 = re.compile(r'^Policy name\s+:\s+(?P<policy_name>.+)')

        # ID                  : 60
        p7 = re.compile(r'^ID\s+:\s+(?P<id>\d+)')

        # Protocol            : [1] MAC
        # Protocol            : [3] IPV4
        # Protocol            : [4] IPV6
        p8 = re.compile(r'^Protocol\s+:\s+\[\d+\]\s+(?P<protocol>\S+)')

        # Feature             : [1] AAL_FEATURE_PACL
        p9 = re.compile(r'^Feature\s+:\s+\[\d+\]\s+(?P<feature>\S+)')

        # Number of ACLs      : 1
        p10 = re.compile(r'^Number of ACLs\s+:\s+(?P<number_of_acls>\d+)')

        # Acl number    : 1
        p11 = re.compile(r'^Acl number\s+:\s+(?P<acl_number>\d+)')

        # Acl handle      : 0x500000f0
        p12 = re.compile(r'^Acl handle\s+:\s+(?P<acl_handle>\S+)')

        # Acl flags       : 0x00000001
        p13 = re.compile(r'^Acl flags\s+:\s+(?P<acl_flags>\S+)')

        # Number of ACEs  : 5
        p14 = re.compile(r'^Number of ACEs\s+:\s+(?P<number_of_aces>\d+)')

        # Ace handle [1] : 0xb4000185
        p15 = re.compile(r'^Ace handle \[(?P<index>\d+)\]\s+:\s+(?P<ace_handle>\S+)')

        # Number of VMRs        : 4
        p16 = re.compile(r'^Number of VMRs\s+:\s+(?P<vmrs>\d+)')

        # ---------------- Parsing loop ----------------
        for line in output.splitlines():
            line = line.strip()

            # INTERFACE: TenGigabitEthernet1/0/1
            m = p0.match(line)
            if m:
                current_intf = m.group('interface')
                intf_dict = ret_dict.setdefault('interfaces', {}).setdefault(current_intf, {})
                current_direction = None
                current_protocol = None
                current_acl = None
                dir_dict = None
                proto_dict = None
                policy = None
                acl_entry = None
                continue

            # MAC 0000.0000.0000
            m = p1.match(line)
            if m and current_intf:
                intf_dict['mac'] = m.group('mac')
                continue

            # Direction:  Input
            # Direction:  Output
            m = p2.match(line)
            if m and current_intf:
                current_direction = m.group('direction').strip().lower()

                dir_dict = intf_dict.setdefault('directions', {}) \
                                     .setdefault(current_direction, {'protocols': {}})

                current_protocol = None
                current_acl = None
                proto_dict = None
                policy = None
                acl_entry = None
                continue

            # Protocol Type:MAC
            # Protocol Type:IPv4
            # Protocol Type:IPv6
            m = p3.match(line)
            if m and current_intf and current_direction:
                current_protocol = m.group('protocol').lower()

                proto_dict = dir_dict['protocols'].setdefault(current_protocol, {'policy': {}})
                policy = proto_dict['policy']
                continue

            # Policy Intface Handle: 0xee0000b5
            m = p4.match(line)
            if m and policy is not None:
                policy['policy_intf_handle'] = m.group('policy_intf_handle')
                continue

            # Policy handle       : 0x8c0000ad
            m = p5.match(line)
            if m and policy is not None:
                policy['policy_handle'] = m.group('policy_handle')
                continue

            # Policy name         : pacl1
            m = p6.match(line)
            if m and policy is not None:
                policy['policy_name'] = m.group('policy_name')
                continue

            # ID                  : 60
            m = p7.match(line)
            if m and policy is not None:
                policy['id'] = int(m.group('id'))
                continue

            # Protocol            : [1] MAC
            # Protocol            : [3] IPV4
            # Protocol            : [4] IPV6
            m = p8.match(line)
            if m and policy is not None:
                policy['protocol'] = m.group('protocol')
                continue

            # Feature             : [1] AAL_FEATURE_PACL
            m = p9.match(line)
            if m and policy is not None:
                policy['feature'] = m.group('feature')
                continue

            # Number of ACLs      : 1
            m = p10.match(line)
            if m and policy is not None:
                policy['number_of_acls'] = int(m.group('number_of_acls'))
                policy.setdefault('acls', {})
                continue

            # Acl number    : 1
            m = p11.match(line)
            if m and policy is not None:
                current_acl = m.group('acl_number')  # STRING key
                acl_entry = policy['acls'].setdefault(current_acl, {'aces': {}})
                continue

            # Acl handle      : 0x500000f0
            m = p12.match(line)
            if m and acl_entry is not None:
                acl_entry['acl_handle'] = m.group('acl_handle')
                continue

            # Acl flags       : 0x00000001
            m = p13.match(line)
            if m and acl_entry is not None:
                acl_entry['acl_flags'] = m.group('acl_flags')
                continue

            # Number of ACEs  : 5
            m = p14.match(line)
            if m and acl_entry is not None:
                acl_entry['number_of_aces'] = int(m.group('number_of_aces'))
                continue

            # Ace handle [1] : 0xb4000185
            m = p15.match(line)
            if m and acl_entry is not None:
                idx = m.group('index')  # STRING key
                acl_entry.setdefault('aces', {})[idx] = {'ace_handle': m.group('ace_handle')}
                continue

            # Number of VMRs        : 4
            m = p16.match(line)
            if m and policy is not None:
                policy['number_of_vmrs'] = int(m.group('vmrs'))
                continue

        return ret_dict
       
class ShowIpAccessListOutboundSchema(MetaParser):
    """Schema for show ip access-list outbound"""
    schema = {
        "acl": {
            Any(): {
                "name": str,
                "type": str,
                "aces": {
                    Any(): {
                        "sequence": int,
                        "actions": {
                            "forwarding": str
                        },
                        "protocol": str,
                        "source": {
                            "address": str,
                            "wildcard_bits": str
                        },
                        "destination": {
                            "address": str,
                            "wildcard_bits": str
                        },
                        "matches": int
                    }
                }
            }
        }
    }


class ShowIpAccessListOutbound(ShowIpAccessListOutboundSchema):
    """Parser for show ip access-list outbound"""

    cli_command = "show ip access-list outbound"

    def cli(self, output=None):
        if output is None:
            output = self.device.execute(self.cli_command)

        ret_dict = {}

        # Extended IP access list outbound
        p1 = re.compile(r"^\s*Extended\s+IP\s+access\s+list\s+(?P<name>\S+)\s*$")
        #     10 permit tcp 100.1.1.0 0.0.0.255 200.1.1.0 0.0.0.255
        p2 = re.compile(
            r"^\s*(?P<sequence>\d+)\s+(?P<forwarding>permit|deny)\s+(?P<protocol>\S+)\s+"
            r"(?P<src_addr>\d+\.\d+\.\d+\.\d+)\s+(?P<src_wb>\d+\.\d+\.\d+\.\d+)\s+"
            r"(?P<dst_addr>\d+\.\d+\.\d+\.\d+)\s+(?P<dst_wb>\d+\.\d+\.\d+\.\d+)"
            r"(?:\s+\((?P<matches>\d+)\s+matches\))?\s*$"
        )

        acl_name = None

        for line in output.splitlines():
            line = line.strip()
            if not line:
                continue

            # Extended IP access list outbound
            m = p1.match(line)
            if m:
                name = m.groupdict()["name"]
                acl_name = name
                acl_dict = ret_dict.setdefault("acl", {}).setdefault(name, {})
                acl_dict["name"] = name
                acl_dict["type"] = "extended"
                continue

            # 10 permit tcp 100.1.1.0 0.0.0.255 200.1.1.0 0.0.0.255
			
            m = p2.match(line)
            if m and acl_name:
                group = m.groupdict()
                seq = int(group["sequence"])

                seq_dict = (
                    ret_dict
                    .setdefault("acl", {})
                    .setdefault(acl_name, {})
                    .setdefault("aces", {})
                    .setdefault(seq, {})
                )

                matches_val = group.get("matches")

                seq_dict.update({
                    "sequence": seq,
                    "protocol": group["protocol"],
                    "matches": int(matches_val) if matches_val else 0,
                })

                seq_dict.setdefault("actions", {}).update({
                    "forwarding": group["forwarding"],
                })
                seq_dict.setdefault("source", {}).update({
                    "address": group["src_addr"],
                    "wildcard_bits": group["src_wb"],
                })
                seq_dict.setdefault("destination", {}).update({
                    "address": group["dst_addr"],
                    "wildcard_bits": group["dst_wb"],
                })
                continue

        return ret_dict

          
class ShowIpAccessListInboundSchema(MetaParser):
    """Schema for show ip access-list inbound"""
    schema = {
        "acls": {
            Any(): {
                "name": str,
                "type": str,
                "aces": {
                    Any(): {
                        "sequence": int,
                        "action": str,
                        "protocol": str,
                        "source": {
                            "address": str,
                            "wildcard_bits": str
                        },
                        "destination": {
                            "address": str,
                            "wildcard_bits": str
                        },
                        "matches": int
                    }
                }
            }
        }
    }


class ShowIpAccessListInbound(ShowIpAccessListInboundSchema):
    """Parser for show ip access-list inbound"""

    cli_command = "show ip access-list inbound"

    def cli(self, output=None):
      if output is None:
          output = self.device.execute(self.cli_command)

      ret_dict = {}

      # Extended IP access list inbound
      p1 = re.compile(r"^\s*Extended\s+IP\s+access\s+list\s+(?P<name>\S+)\s*$")

      # 10 deny tcp 200.1.1.0 0.0.0.255 100.1.1.0 0.0.0.255
      p2 = re.compile(
          r"^\s*(?P<sequence>\d+)\s+(?P<action>permit|deny)\s+(?P<protocol>\S+)\s+"
          r"(?P<src_addr>\d+\.\d+\.\d+\.\d+)\s+(?P<src_wild>\d+\.\d+\.\d+\.\d+)\s+"
          r"(?P<dst_addr>\d+\.\d+\.\d+\.\d+)\s+(?P<dst_wild>\d+\.\d+\.\d+\.\d+)"
          r"(?:\s*\((?P<matches>\d+)\s+matches\))?\s*$"
      )

      acl_name = None

      for line in output.splitlines():
          line = line.rstrip()
          if not line:
              continue

          # Extended IP access list inbound
          m = p1.match(line)
          if m:
              name = m.group("name")
              acl_name = name
              acls = ret_dict.setdefault("acls", {})
              acl_dict = acls.setdefault(name, {})
              acl_dict.update({
                  "name": name,
                  "type": "extended",
              })
              continue

          # 10 deny tcp 200.1.1.0 0.0.0.255 100.1.1.0 0.0.0.255
          m = p2.match(line)
          if m and acl_name:
              gd = m.groupdict()
              seq = gd["sequence"]

              acls = ret_dict.setdefault("acls", {})
              acl_dict = acls.setdefault(acl_name, {})
              aces = acl_dict.setdefault("aces", {})
              ace = aces.setdefault(seq, {})

              matches_val = gd.get("matches")
              ace.update({
                  "sequence": int(gd["sequence"]),
                  "action": gd["action"],
                  "protocol": gd["protocol"],
                  "matches": int(matches_val) if matches_val else 0,
              })

              src = ace.setdefault("source", {})
              src.update({
                  "address": gd["src_addr"],
                  "wildcard_bits": gd["src_wild"],
              })

              dst = ace.setdefault("destination", {})
              dst.update({
                  "address": gd["dst_addr"],
                  "wildcard_bits": gd["dst_wild"],
              })
              continue

      return ret_dict
