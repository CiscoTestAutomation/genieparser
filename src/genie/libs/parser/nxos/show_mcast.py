"""show_mcast.py

NXOS parsers for the following show commands:

    * show ip mroute vrf all
    * show l2 mroute
    * show ipv6 mroute
    * show ipv6 mroute vrf all
    * Show ipv6 mroute summary vrf all
    * show ipv6 mroute summary count
    * Show ip mroute summary vrf all
    * Show ip mroute shared-tree vrf all
    * Show ip mroute summary count
    * Show ip mroute <group> summary
    * Show ip mroute detail
    * Show ip mroute sr umnat
    * Show ip static-route multicast
    * Show ipv6 static-route multicast
    * Show ip mroute sr {group}
    * Show ip mroute <group> <source> source-tree vrf all
    * show forwarding distribution ipv6 multicast route

"""

# Python
import re
# Metaparser
from genie.metaparser import MetaParser
from genie.metaparser.util.schemaengine import Schema, Any, Optional, ListOf
from genie.libs.parser.nxos.show_vrf import  ShowVrf
from genie.libs.parser.utils.common import Common

# ===================================
# Parser for 'show ip mroute vrf all'
# ===================================

class ShowIpMrouteVrfAllSchema(MetaParser):
    """Schema for show ip mroute vrf all"""

    schema = {'vrf':         
                {Any():
                    {'address_family':
                        {Any(): 
                            {Optional('multicast_group'): 
                                {Any(): 
                                    {Optional('source_address'): 
                                        {Any(): 
                                            {Optional('uptime'): str,
                                             Optional('flags'): str,
                                             Optional('oil_count'): int,
                                             Optional('bidir'): bool,
                                             Optional('incoming_interface_list'):
                                                {Any(): 
                                                    {Optional('rpf_nbr'): str,
                                                     Optional('internal'): bool,
                                                     Optional('router_id'): str
                                                    },
                                                },
                                             Optional('outgoing_interface_list'): 
                                                {Any(): 
                                                    {Optional('oil_uptime'): str,
                                                     Optional('oil_flags'): str,
                                                     Optional('flag'): str,
                                                    },
                                                },
                                            },
                                        },
                                    },
                                },
                            },
                        },
                    }
                },
            }

class ShowIpMrouteVrfAll(ShowIpMrouteVrfAllSchema):
    """Parser for show ip mroute vrf all"""

    cli_command = 'show ip mroute vrf all'
    exclude = [
        'flags',
        'incoming_interface_list',
        'oil_count',
        'outgoing_interface_list',
        'oil_flags',
        'oil_uptime',
        'uptime']

    def cli(self, output=None):
        if output is None:
            out = self.device.execute(self.cli_command)
        else:
            out = output

        mroute_dict = {}

        for line in out.splitlines():
            line = line.rstrip()

            # IP Multicast Routing Table for VRF "default" 
            p1 = re.compile(r'^\s*(?P<address_family>[\w\W]+) [mM]ulticast'
                             r' +[rR]outing +[tT]able +for +VRF '
                            r'+(?P<vrf>\S+)$')
            m = p1.match(line)
            if m:
                vrf = m.groupdict()['vrf']
                vrf = vrf.replace('"',"")
                address_family = m.groupdict()['address_family'].lower()
                address_family += 'v4'

                if 'vrf' not in mroute_dict:
                    mroute_dict['vrf'] = {}
                if vrf not in mroute_dict['vrf']:
                    mroute_dict['vrf'][vrf] = {}
                if 'address_family' not in mroute_dict['vrf'][vrf]:
                    mroute_dict['vrf'][vrf]['address_family'] = {}
                if address_family not in mroute_dict['vrf'][vrf]['address_family']:
                    mroute_dict['vrf'][vrf]['address_family'][address_family] = {}
                continue

            # (*, 232.0.0.0/8), uptime: 9w2d, pim ip 
            # (*, 228.0.0.0/8), bidir, uptime: 10w5d, pim ip 
            # (*, ff03:0:0:1::1/128), uptime: 3d23h, pim6 ipv6 
            p2 = re.compile(r'^\s*\((?P<source_address>[0-9\.\*\/]+),'
                            r' +(?P<multicast_group>[a-zA-Z0-9\.\/\:]+)\),'
                            r' *(?P<bidir>(\S+))? *uptime:'
                            r' +(?P<uptime>[0-9a-zA-Z\:\.]+)(,)?(?:'
                            r' *(?P<flag>[0-9a-zA-Z\(\)\s]+))?$')
            m = p2.match(line)
            if m:
                source_address = m.groupdict()['source_address']
                multicast_group = m.groupdict()['multicast_group']
                uptime = m.groupdict()['uptime']
                flag = m.groupdict()['flag']
                bidir = m.groupdict()['bidir']
                if flag:
                    flag = ' '.join(sorted(flag.split()))

                if 'multicast_group' not in mroute_dict['vrf'][vrf]['address_family'][address_family]:
                    mroute_dict['vrf'][vrf]['address_family'][address_family]['multicast_group'] = {}
                if multicast_group not in mroute_dict['vrf'][vrf]['address_family'][address_family]\
                ['multicast_group']:
                    mroute_dict['vrf'][vrf]['address_family'][address_family]['multicast_group'][multicast_group] = {}
                if 'source_address' not in mroute_dict['vrf'][vrf]['address_family'][address_family]\
                ['multicast_group'][multicast_group]:
                    mroute_dict['vrf'][vrf]['address_family'][address_family]['multicast_group'][multicast_group]\
                    ['source_address'] = {}
                if source_address not in mroute_dict['vrf'][vrf]['address_family'][address_family]\
                        ['multicast_group'][multicast_group]['source_address']:
                    mroute_dict['vrf'][vrf]['address_family'][address_family]['multicast_group'][multicast_group]\
                        ['source_address'][source_address] = {}
                mroute_dict['vrf'][vrf]['address_family'][address_family]['multicast_group'][multicast_group]\
                    ['source_address'][source_address]['uptime'] = uptime
                mroute_dict['vrf'][vrf]['address_family'][address_family]['multicast_group'][multicast_group]\
                    ['source_address'][source_address]['flags'] = ' '.join(sorted(flag.split()))
                if bidir:
                    mroute_dict['vrf'][vrf]['address_family'][address_family]['multicast_group'][multicast_group]\
                        ['source_address'][source_address]['bidir'] = True

                continue

            # Incoming interface: Null, RPF nbr: 0.0.0.0 
            # Incoming interface: Ethernet1/9, RPF nbr: 10.234.1.2, internal (Router-Id: 2.2.2.2)
            p3 = re.compile(r'^\s*Incoming +interface:'
                            r' +(?P<incoming_interface>[a-zA-Z0-9\/\-\.]+),'
                            r' +RPF +nbr: +(?P<rpf_nbr>[0-9\.]+)(, *(?P<internal>internal))?'
                            r'(?: +\(Router-Id: +(?P<router_id>[0-9\.]+)\))?$')
            m = p3.match(line)
            if m:
                incoming_interface = m.groupdict()['incoming_interface']
                rpf_nbr = m.groupdict()['rpf_nbr']
                internal = m.groupdict().get('internal')
                router_id = m.groupdict().get('router_id')
                if 'incoming_interface_list' not in mroute_dict['vrf'][vrf]['address_family'][address_family]\
                ['multicast_group'][multicast_group]['source_address'][source_address]:
                    mroute_dict['vrf'][vrf]['address_family'][address_family]['multicast_group'][multicast_group]\
                    ['source_address'][source_address]['incoming_interface_list'] = {}
                if incoming_interface not in mroute_dict['vrf'][vrf]['address_family'][address_family]['multicast_group']\
                [multicast_group]['source_address'][source_address]['incoming_interface_list']:
                    mroute_dict['vrf'][vrf]['address_family'][address_family]['multicast_group'][multicast_group]\
                    ['source_address'][source_address]\
                    ['incoming_interface_list'][incoming_interface] = {}
                mroute_dict['vrf'][vrf]['address_family'][address_family]['multicast_group'][multicast_group]['source_address']\
                [source_address]['incoming_interface_list'][incoming_interface]['rpf_nbr'] = rpf_nbr
                if internal:
                    mroute_dict['vrf'][vrf]['address_family'][address_family]['multicast_group'][multicast_group]['source_address']\
                    [source_address]['incoming_interface_list'][incoming_interface]['internal'] = True
                if router_id:
                    mroute_dict['vrf'][vrf]['address_family'][address_family]['multicast_group'][multicast_group]\
                    ['source_address'][source_address]['incoming_interface_list'][incoming_interface]['router_id'] = router_id
                continue

            # Outgoing interface list: (count: 0) 
            p4 =  re.compile(r'^\s*Outgoing +interface +list: +\(count:'
                              r' +(?P<oil_count>[0-9]+)\)$')
            m = p4.match(line)
            if m:
                oil_count = int(m.groupdict()['oil_count'])
                mroute_dict['vrf'][vrf]['address_family'][address_family]['multicast_group'][multicast_group]\
                ['source_address'][source_address]['oil_count'] = oil_count
                continue

            # loopback2, uptime: 3d11h, igmp 
            # port-channel80, uptime: 3d23h, pim6
            # Vlan200, uptime: 03:01:01, mrib, (bridge-only)
            p5 = re.compile(r'^\s*(?:(?P<outgoing_interface>[a-zA-Z0-9\/\.\-]+),)?'
                            r' +uptime: +(?:(?P<oil_uptime>[a-zA-Z0-9\:]+),)?'
                            r' +(?:(?P<oil_flags>[a-zA-Z0-9\,\.\(\)\s]+))?(, *\((?P<flag>[\S\s]+)\))?$')
            m = p5.match(line)
            if m:
                outgoing_interface = m.groupdict()['outgoing_interface']
                oil_uptime = m.groupdict()['oil_uptime']
                oil_flags = m.groupdict()['oil_flags']
                flag = m.groupdict().get('flag')

                if 'outgoing_interface_list' not in mroute_dict['vrf'][vrf]['address_family'][address_family]\
                ['multicast_group'][multicast_group]['source_address'][source_address]:
                    mroute_dict['vrf'][vrf]['address_family'][address_family]['multicast_group'][multicast_group]\
                    ['source_address'][source_address]['outgoing_interface_list'] = {}
                if outgoing_interface not in mroute_dict['vrf'][vrf]['address_family'][address_family]['multicast_group']\
                [multicast_group]['source_address'][source_address]['outgoing_interface_list']:
                    mroute_dict['vrf'][vrf]['address_family'][address_family]['multicast_group'][multicast_group]\
                    ['source_address'][source_address]['outgoing_interface_list']\
                    [outgoing_interface] = {}
                mroute_dict['vrf'][vrf]['address_family'][address_family]['multicast_group'][multicast_group]\
                ['source_address'][source_address]['outgoing_interface_list']\
                [outgoing_interface]['oil_uptime'] = oil_uptime
                mroute_dict['vrf'][vrf]['address_family'][address_family]['multicast_group'][multicast_group]\
                ['source_address'][source_address]['outgoing_interface_list']\
                [outgoing_interface]['oil_flags'] = ' '.join(sorted(oil_flags.split()))
                if flag:
                    mroute_dict['vrf'][vrf]['address_family'][address_family]['multicast_group'][multicast_group]\
                    ['source_address'][source_address]['outgoing_interface_list']\
                    [outgoing_interface]['flag'] = flag
                continue

        return mroute_dict


# ==============================
# Parser for 'show l2 mroute'
# ==============================

class ShowL2MrouteSchema(MetaParser):
    """Schema for show l2 mroute"""

    schema = {
        'l2_mroute': {
            'vlan': {
                Any(): {
                    'source_address': {
                        Any(): {
                            'multicast_group': {
                                Any(): {
                                    'uptime': str,
                                    'protocol': str,
                                    Optional('route_type'): str,
                                    Optional('route_flags'): str,
                                    'oil_count': int,
                                    'outgoing_interface_list': {
                                        Any(): {
                                            'uptime': str,
                                            'protocol': str,
                                        },
                                    },
                                },
                            },
                        },
                    },
                },
            },
        },
    }


class ShowL2Mroute(ShowL2MrouteSchema):
    """Parser for show l2 mroute"""

    cli_command = 'show l2 mroute'

    exclude = [
        'outgoing_interface_list',
        'uptime',
    ]

    def cli(self, command='', output=None):
        if output is None:
            output = self.device.execute(command or self.cli_command)

        ret_dict = {}
        route_dict = None

        # (vlan/1, *, *), Router ports (OMF), uptime: 22:46:48, igmp
        # (vlan/100, 0.0.0.0, 239.1.0.1), uptime: 00:05:05, igmp
        p1 = re.compile(r'^\(vlan/(?P<vlan>[0-9]+), +(?P<source_address>[0-9\.\*]+), +(?P<multicast_group>[0-9\.\*]+)\),(?: +(?P<route_type>[a-zA-Z ]+) +\((?P<route_flags>[^)]+)\),)? +uptime: +(?P<uptime>[0-9a-zA-Z\:\.]+), +(?P<protocol>\S+)$')

        # Outgoing interface list: (count: 1)
        p2 = re.compile(r'^Outgoing +interface +list: +\(count: +(?P<oil_count>[0-9]+)\)$')

        # Interface Ethernet1/1, uptime: 00:05:22, igmp
        p3 = re.compile(r'^Interface +(?P<interface>[a-zA-Z0-9\/\-\.]+), +uptime: +(?P<uptime>[0-9a-zA-Z\:\.]+), +(?P<protocol>\S+)$')

        for line in output.splitlines():
            line = line.strip()
            if not line:
                continue

            # (vlan/1, *, *), Router ports (OMF), uptime: 22:46:48, igmp
            # (vlan/100, 0.0.0.0, 239.1.0.1), uptime: 00:05:05, igmp
            m = p1.match(line)
            if m:
                groups = m.groupdict()
                vlan = groups['vlan']
                source_address = groups['source_address']
                multicast_group = groups['multicast_group']
                route_dict = ret_dict.setdefault('l2_mroute', {}) \
                    .setdefault('vlan', {}) \
                    .setdefault(vlan, {}) \
                    .setdefault('source_address', {}) \
                    .setdefault(source_address, {}) \
                    .setdefault('multicast_group', {}) \
                    .setdefault(multicast_group, {})
                route_dict.update({
                    'uptime': groups['uptime'],
                    'protocol': groups['protocol'],
                })
                if groups.get('route_type'):
                    route_dict['route_type'] = groups['route_type'].strip()
                if groups.get('route_flags'):
                    route_dict['route_flags'] = groups['route_flags']
                continue

            # Outgoing interface list: (count: 1)
            m = p2.match(line)
            if m and route_dict is not None:
                groups = m.groupdict()
                route_dict['oil_count'] = int(groups['oil_count'])
                continue

            # Interface Ethernet1/1, uptime: 00:05:22, igmp
            m = p3.match(line)
            if m and route_dict is not None:
                groups = m.groupdict()
                interface = Common.convert_intf_name(groups['interface'])
                interface_dict = route_dict.setdefault(
                    'outgoing_interface_list', {}
                ).setdefault(interface, {})
                interface_dict.update({
                    'uptime': groups['uptime'],
                    'protocol': groups['protocol'],
                })
                continue

        return ret_dict


# =====================================
# Schema for 'show ipv6 mroute'
# Schema for 'show ipv6 mroute vrf all'
# =====================================

class ShowIpv6MrouteVrfAllSchema(MetaParser):
    """Schema for:
        show ipv6 mroute
        show ipv6 mroute vrf all"""

    schema = {'vrf':
                {Any():
                    {'address_family':
                        {Any():
                            {Optional('multicast_group'):
                                {Any():
                                    {Optional('source_address'):
                                        {Any():
                                            {Optional('uptime'): str,
                                             Optional('flags'): str,
                                             Optional('oil_count'): str,
                                             Optional('bidir'): bool,
                                             Optional('incoming_interface_list'):
                                                {Any():
                                                    {Optional('rpf_nbr'): str,
                                                     Optional('internal'): bool,
                                                     Optional('router_id'): str
                                                    },
                                                },
                                             Optional('outgoing_interface_list'):
                                                {Any():
                                                    {Optional('oil_uptime'): str,
                                                     Optional('oil_flags'): str,
                                                     Optional('oif_rpf'): str
                                                    },
                                                },
                                            },
                                        },
                                    },
                                },
                            },
                        },
                    },
                },
            }

class ShowIpv6MrouteVrfAll(ShowIpv6MrouteVrfAllSchema):
    """Parser for:
        show ipv6 mroute
        show ipv6 mroute vrf all"""

    cli_command = ['show ipv6 mroute', 'show ipv6 mroute vrf all']
    exclude = [
        'last_reported',
        'uptime',
        'oil_uptime',
        'incoming_interface_list']

    def cli(self, command, output=None, **kwargs):
        # Parser for show ipv6 mroute
        # Parser for show ipv6 mroute vrf all
        if output is None:
            output = self.device.execute(command)

        ipv6_mroute_vrf_all_dict = {}
        route_dict = None
        vrf = None
        address_family = None

        # IPv6 Multicast Routing Table for VRF "default"
        # IPv6 Multicast Routing Table for VRF "vxlan-1001"
        p1 = re.compile(
            r'^(?P<address_family>\S+) +[mM]ulticast +[rR]outing +'
            r'[tT]able +for +VRF +"(?P<vrf>[^"]+)"$'
        )

        # (*, ff30::/12), uptime: 3d11h, pim6 ipv6
        # (*, ff03:3::/64), bidir, uptime: 10w5d, pim6
        p2 = re.compile(
            r'^\((?P<source_address>[^,\s]+), +'
            r'(?P<multicast_group>[^)\s]+)\), +'
            r'(?:(?P<bidir>bidir), +)?uptime: +'
            r'(?P<uptime>[0-9a-zA-Z:\.]+)'
            r'(?:, +(?P<flag>[a-zA-Z0-9 ]+))?$'
        )

        # Incoming interface: Null, RPF nbr: 0::
        # Incoming interface: Vlan71, RPF nbr: 2001:1:1:4d::1, internal (Router-Id: 2.2.2.2)
        p3 = re.compile(
            r'^Incoming +interface: +'
            r'(?P<incoming_interface>[a-zA-Z0-9/\.\-]+), +'
            r'RPF +nbr: +(?P<rpf_nbr>[^,\s]+)'
            r'(?: *, *(?P<internal>internal))?'
            r'(?: +\(Router-Id: +(?P<router_id>[0-9\.]+)\))?$'
        )

        # Outgoing interface list: (count: 0)
        # Outgoing interface list: (count: 2) (Fabric OIF)
        p4 = re.compile(
            r'^Outgoing +interface +list: +\(count: +'
            r'(?P<oil_count>[0-9]+)\)(?: +\(Fabric +OIF\))?$'
        )

        # loopback2, uptime: 3d11h, igmp
        # port-channel80, uptime: 3d23h, pim6
        # Vlan71, uptime: 06:53:02, m6rib, (RPF)
        # Vlan71, uptime: 06:53:02, m6rib, (bridge-only)
        p5 = re.compile(
            r'^(?P<outgoing_interface>[a-zA-Z0-9/\.\-]+), +'
            r'uptime: +(?P<oil_uptime>[a-zA-Z0-9:]+), +'
            r'(?P<oil_flags>\w+)(?:, +\((?P<oif_rpf>RPF|bridge-only)\))?$'
        )

        for line in output.splitlines():
            line = line.strip()
            if not line:
                continue

            # IPv6 Multicast Routing Table for VRF "default"
            m = p1.match(line)
            if m:
                group = m.groupdict()
                vrf = group['vrf']
                address_family = group['address_family'].lower()
                address_family_dict = ipv6_mroute_vrf_all_dict.setdefault(
                    'vrf', {}
                ).setdefault(vrf, {}).setdefault(
                    'address_family', {}
                ).setdefault(address_family, {})
                route_dict = None
                continue

            # (*, ff30::/12), uptime: 3d11h, pim6 ipv6
            m = p2.match(line)
            if m and vrf is not None and address_family is not None:
                group = m.groupdict()
                route_dict = address_family_dict.setdefault(
                    'multicast_group', {}
                ).setdefault(
                    group['multicast_group'], {}
                ).setdefault(
                    'source_address', {}
                ).setdefault(group['source_address'], {})
                route_dict['uptime'] = group['uptime']
                if group.get('flag'):
                    route_dict['flags'] = ' '.join(
                        sorted(group['flag'].split())
                    )
                if group.get('bidir'):
                    route_dict['bidir'] = True
                continue

            # Incoming interface: Null, RPF nbr: 0::
            m = p3.match(line)
            if m and route_dict is not None:
                group = m.groupdict()
                incoming_dict = route_dict.setdefault(
                    'incoming_interface_list', {}
                ).setdefault(group['incoming_interface'], {})
                incoming_dict['rpf_nbr'] = group['rpf_nbr']
                if group.get('internal'):
                    incoming_dict['internal'] = True
                if group.get('router_id'):
                    incoming_dict['router_id'] = group['router_id']
                continue

            # Outgoing interface list: (count: 0)
            m = p4.match(line)
            if m and route_dict is not None:
                route_dict['oil_count'] = m.groupdict()['oil_count']
                continue

            # loopback2, uptime: 3d11h, igmp
            m = p5.match(line)
            if m and route_dict is not None:
                group = m.groupdict()
                outgoing_dict = route_dict.setdefault(
                    'outgoing_interface_list', {}
                ).setdefault(group['outgoing_interface'], {})
                outgoing_dict['oil_uptime'] = group['oil_uptime']
                outgoing_dict['oil_flags'] = group['oil_flags']
                if group.get('oif_rpf'):
                    outgoing_dict['oif_rpf'] = group['oif_rpf']
                continue

        return ipv6_mroute_vrf_all_dict



# ===========================================
# Schema for 'show ip static route multicast'
# ===========================================
class ShowIpStaticRouteMulticastSchema(MetaParser):
    """Schema for show ip static-route multicast vrf all"""

    schema = {'vrf': 
                {Any():
                    {Optional('address_family'):
                        {Any():
                            {'mroute':
                                {Any():
                                    {'path':
                                        {Any():
                                            {'neighbor_address': str,
                                             Optional('interface_name'): str,
                                             Optional('vrf_id'): str,
                                             Optional('urib'): bool
                                            }
                                        },
                                    },
                                },
                            },
                        },
                    },
                },
            }


class ShowIpStaticRouteMulticast(ShowIpStaticRouteMulticastSchema):
    """Parser for show ip static-route multicast vrf all"""

    cli_command = 'show ip static-route multicast vrf all'

    def cli(self, output=None):
        # cli implemetation of parsers

        if output is None:
            out = self.device.execute(self.cli_command)
        else:
            out = output

        static_routemulticast_dict = {}

        for line in out.splitlines():
            line = line.rstrip()
            #Mstatic-route for VRF "default"(1) 
            p1 = re.compile(r'^\s*(Static-route|Mstatic-route) +for +VRF'
                             r' +(?P<vrf>[a-zA-Z0-9\"]+) *\((?P<vrf_id>[0-9]+)\)$')
                              
            m = p1.match(line)
            if m:
                vrf = m.groupdict()['vrf']
                vrf = vrf.replace('"',"")
                vrf_id = str(m.groupdict()['vrf_id'])
                vrf_id = vrf_id.replace("(","")
                vrf_id = vrf_id.replace(")","")
                
                
                if 'vrf' not in static_routemulticast_dict:
                    static_routemulticast_dict['vrf'] = {}
                if vrf not in static_routemulticast_dict['vrf']:
                    static_routemulticast_dict['vrf'][vrf] = {}
                continue

            #IPv4 MStatic Routes:
            p2 = re.compile(r'^\s*(?P<address_family>[a-zA-Z0-9]+)'
                             ' +(MStatic|Unicast Static) +Routes:$')
            m = p2.match(line)
            if m:
                address_family = str(m.groupdict()['address_family']).lower()
                
                if 'address_family' not in static_routemulticast_dict['vrf'][vrf]:
                    static_routemulticast_dict['vrf'][vrf]['address_family'] = {}
                if address_family not in static_routemulticast_dict['vrf'][vrf]['address_family']:
                    static_routemulticast_dict['vrf'][vrf]['address_family'][address_family] = {}
                continue

            #10.49.0.0/8, configured nh: 0.0.0.0/32 Null0 
            p3 =  re.compile(r'^\s*(?P<mroute>[0-9\.\/]+), +configured +nh:'
                              r' +(?P<neighbor_address>[a-zA-Z0-9\.\/]+)'
                              r' +(?P<interface_name>[a-zA-Z0-9\.]+)$')
            m = p3.match(line)
            if m:
                mroute = m.groupdict()['mroute']
                interface_name = str(m.groupdict()['interface_name'])
                neighbor_address = str(m.groupdict()['neighbor_address'])


                if 'mroute' not in static_routemulticast_dict['vrf'][vrf]\
                ['address_family'][address_family]:
                    static_routemulticast_dict['vrf'][vrf]['address_family']\
                    [address_family]['mroute'] = {}
                if mroute not in static_routemulticast_dict['vrf'][vrf]\
                ['address_family'][address_family]['mroute']:
                    static_routemulticast_dict['vrf'][vrf]['address_family']\
                    [address_family]['mroute'][mroute] = {} 

                if 'path' not in static_routemulticast_dict['vrf'][vrf]\
                ['address_family'][address_family]['mroute'][mroute]:
                    static_routemulticast_dict['vrf'][vrf]['address_family']\
                    [address_family]['mroute'][mroute]['path'] = {}

                path = neighbor_address + ' ' + interface_name

                if path not in static_routemulticast_dict['vrf'][vrf]\
                ['address_family'][address_family]['mroute'][mroute]['path']:
                    static_routemulticast_dict['vrf'][vrf]['address_family']\
                    [address_family]['mroute'][mroute]['path'][path] = {}

                static_routemulticast_dict['vrf'][vrf]['address_family'][address_family]\
                ['mroute'][mroute]['path'][path]['interface_name'] = interface_name
                static_routemulticast_dict['vrf'][vrf]['address_family'][address_family]\
                ['mroute'][mroute]['path'][path]['neighbor_address'] = neighbor_address
                static_routemulticast_dict['vrf'][vrf]['address_family'][address_family]\
                ['mroute'][mroute]['path'][path]['vrf_id'] = vrf_id
                continue

            # 10.2.2.2/32, configured nh: 0.0.0.0/32%sanity1 Vlan2
            p3_1 = re.compile(r'^\s*(?P<mroute>[0-9\.\/]+), +configured +nh:'
                               r' +(?P<neighbor_address>[a-zA-Z0-9\.\/\%\s]+)$')
            m = p3_1.match(line)
            if m:
                mroute = m.groupdict()['mroute']
                neighbor_address = str(m.groupdict()['neighbor_address'])

                if 'mroute' not in static_routemulticast_dict['vrf'][vrf]\
                ['address_family'][address_family]:
                    static_routemulticast_dict['vrf'][vrf]['address_family']\
                    [address_family]['mroute'] = {}
                if mroute not in static_routemulticast_dict['vrf'][vrf]\
                ['address_family'][address_family]['mroute']:
                    static_routemulticast_dict['vrf'][vrf]['address_family']\
                    [address_family]['mroute'][mroute] = {} 
                if 'path' not in static_routemulticast_dict['vrf'][vrf]\
                ['address_family'][address_family]['mroute'][mroute]:
                    static_routemulticast_dict['vrf'][vrf]['address_family']\
                    [address_family]['mroute'][mroute]['path'] = {}
                path = neighbor_address
                if path not in static_routemulticast_dict['vrf'][vrf]\
                ['address_family'][address_family]['mroute'][mroute]['path']:
                    static_routemulticast_dict['vrf'][vrf]['address_family']\
                    [address_family]['mroute'][mroute]['path'][path] = {}
                static_routemulticast_dict['vrf'][vrf]['address_family']\
                [address_family]['mroute'][mroute]['path'][path]\
                ['neighbor_address'] = neighbor_address
                static_routemulticast_dict['vrf'][vrf]['address_family']\
                [address_family]['mroute'][mroute]['path'][path]['vrf_id'] = vrf_id
                continue

            # (installed in urib) 
            p4 = re.compile(r'^\s*(?P<urib>(\(installed in urib\))+)$')
            m = p4.match(line)
            if m:
                urib = bool(m.groupdict()['urib'])
                static_routemulticast_dict['vrf'][vrf]['address_family']\
                [address_family]['mroute'][mroute]['path'][path]['urib'] = True
                continue

        return static_routemulticast_dict


# =============================================
# Parser for 'show ipv6 static route multicast'
# =============================================

class ShowIpv6StaticRouteMulticastSchema(MetaParser):
    """Schema for show ipv6 static-route multicast vrf all"""

    schema = {'vrf':
                {Any():
                    {'address_family':
                        {Any():
                            {Optional('mroute'):
                                {Any():
                                    {Optional('path'):
                                        {Any():
                                            {Optional('neighbor_address'): str,
                                             Optional('nh_vrf'): str,
                                             Optional('reslv_tid'): str,
                                             Optional('interface_name'): str,
                                             Optional('rnh_status'): str,
                                             Optional('bfd_enable'): bool,
                                             Optional('vrf_id'): str,
                                             Optional('preference'): str,
                                             Optional('mroute_int'): str
                                            },
                                        },
                                    },
                                },
                            },
                        },
                    },
                },
            }

class ShowIpv6StaticRouteMulticast(ShowIpv6StaticRouteMulticastSchema):
    """Parser for show ipv6 static-route multicast vrf all"""

    cli_command = 'show ipv6 static-route multicast vrf all'

    def cli(self, output=None):
        # cli implementation of parsers '''
        if output is None:
            out = self.device.execute(self.cli_command)
        else:
            out = output

        ipv6_multicast_dict = {}

        for line in out.splitlines():
            line = line.rstrip()

            # IPv6 Configured Static Routes for VRF "default"(1) 
            p1 = re.compile(r'^\s*(?P<address_family>[\w\W]+) +Configured +Static +Routes +for +VRF'
                             r' +(?P<vrf>[a-zA-Z0-9\"]+) *\((?P<vrf_id>[0-9]+)\)$')
            m = p1.match(line)
            if m:
                vrf = m.groupdict()['vrf']
                vrf = vrf.replace('"',"")
                vrf_id = m.groupdict()['vrf_id']
                vrf_id = vrf_id.replace("(","")
                vrf_id = vrf_id.replace(")","")
                address_family = m.groupdict()['address_family'].lower()

                if 'vrf' not in ipv6_multicast_dict:
                    ipv6_multicast_dict['vrf'] = {}
                if vrf not in ipv6_multicast_dict['vrf']:
                    ipv6_multicast_dict['vrf'][vrf] = {}
                if 'address_family' not in ipv6_multicast_dict['vrf'][vrf]:
                    ipv6_multicast_dict['vrf'][vrf]['address_family'] = {}
                if address_family not in ipv6_multicast_dict['vrf'][vrf]['address_family']:
                    ipv6_multicast_dict['vrf'][vrf]['address_family'][address_family] = {}
                continue

            # 2001:db8:51a5::/16 -> Null0, preference: 1
            p2 = re.compile(r'^\s*(?P<mroute>[a-zA-Z0-9\:\/]+) +->'
                             r' +(?P<mroute_int>[\w\W]+), preference:'
                             r' +(?P<preference>[0-9]+)$')
            m = p2.match(line)
            if m:
                mroute = m.groupdict()['mroute']
                preference = m.groupdict()['preference']
                mroute_int = m.groupdict()['mroute_int']

                if 'mroute' not in ipv6_multicast_dict['vrf'][vrf]['address_family'][address_family]:
                    ipv6_multicast_dict['vrf'][vrf]['address_family'][address_family]['mroute'] = {}
                if mroute not in ipv6_multicast_dict['vrf'][vrf]['address_family'][address_family]['mroute']:
                    ipv6_multicast_dict['vrf'][vrf]['address_family'][address_family]['mroute'][mroute] = {}                
                continue

            # nh_vrf(default) reslv_tid 80000001 
            p3 = re.compile(r'^\s*nh_vrf *(?P<nh_vrf>[a-zA-Z0-9\(\)]+)'
                             ' +reslv_tid +(?P<reslv_tid>[0-9]+)$')
            m = p3.match(line)
            if m:
                nh_vrf = m.groupdict()['nh_vrf']
                nh_vrf = nh_vrf.replace("(","")
                nh_vrf = nh_vrf.replace(")","")
                reslv_tid = m.groupdict()['reslv_tid']
                continue

            # real-next-hop: 0::, interface: Null0 
            p4 =  re.compile(r'^\s*real-next-hop: +(?P<neighbor_address>[a-zA-Z0-9\:]+),'
                              r' +interface: +(?P<interface_name>[\w\W]+)$')
            m = p4.match(line)
            if m:
                neighbor_address = m.groupdict()['neighbor_address']
                interface_name = m.groupdict()['interface_name']

                if 'path' not in ipv6_multicast_dict['vrf'][vrf]['address_family'][address_family]\
                ['mroute'][mroute]:
                    ipv6_multicast_dict['vrf'][vrf]['address_family'][address_family]['mroute']\
                    [mroute]['path'] = {}

                path = neighbor_address + ' ' + interface_name

                if path not in ipv6_multicast_dict['vrf'][vrf]['address_family'][address_family]\
                ['mroute'][mroute]['path']:
                    ipv6_multicast_dict['vrf'][vrf]['address_family'][address_family]['mroute']\
                    [mroute]['path'][path] = {}

                ipv6_multicast_dict['vrf'][vrf]['address_family'][address_family]['mroute'][mroute]\
                ['path'][path]['neighbor_address'] = neighbor_address
                ipv6_multicast_dict['vrf'][vrf]['address_family'][address_family]['mroute'][mroute]\
                ['path'][path]['interface_name'] = interface_name
                ipv6_multicast_dict['vrf'][vrf]['address_family'][address_family]['mroute'][mroute]\
                ['path'][path]['preference'] = preference
                ipv6_multicast_dict['vrf'][vrf]['address_family'][address_family]['mroute'][mroute]\
                ['path'][path]['nh_vrf'] = nh_vrf
                ipv6_multicast_dict['vrf'][vrf]['address_family'][address_family]['mroute'][mroute]\
                ['path'][path]['reslv_tid'] = reslv_tid
                continue

            # rnh(not installed in u6rib) 
            p5 = re.compile(r'^\s*rnh(?P<rnh_status>[a-zA-Z0-9\(\)\s]+)$')
            m = p5.match(line)
            if m:
                rnh_status = str(m.groupdict()['rnh_status'])
                rnh_status = rnh_status.replace("(","")
                rnh_status = rnh_status.replace(")","")

                ipv6_multicast_dict['vrf'][vrf]['address_family'][address_family]['mroute'][mroute]\
                ['path'][path]['rnh_status'] = rnh_status
                continue

            # bfd_enabled no
            p6 = re.compile(r'^\s*bfd_enabled +(?P<bfd_enable>(no)+)$')
            m = p6.match(line)
            if m:
                bfd_enable = m.groupdict()['bfd_enable']

                ipv6_multicast_dict['vrf'][vrf]['address_family'][address_family]['mroute'][mroute]\
                ['path'][path]['bfd_enable'] = False
                ipv6_multicast_dict['vrf'][vrf]['address_family'][address_family]['mroute'][mroute]\
                ['path'][path]['vrf_id'] = vrf_id
                ipv6_multicast_dict['vrf'][vrf]['address_family'][address_family]['mroute'][mroute]\
                ['path'][path]['mroute_int'] = mroute_int
                continue

            # bfd_enabled yes
            p6 = re.compile(r'^\s*bfd_enabled +(?P<bfd_enable>(yes)+)$')
            m = p6.match(line)
            if m:
                bfd_enable = m.groupdict()['bfd_enable']

                ipv6_multicast_dict['vrf'][vrf]['address_family'][address_family]['mroute'][mroute]\
                ['path'][path]['bfd_enable'] = True
                ipv6_multicast_dict['vrf'][vrf]['address_family'][address_family]['mroute'][mroute]\
                ['path'][path]['vrf_id'] = vrf_id
                ipv6_multicast_dict['vrf'][vrf]['address_family'][address_family]['mroute'][mroute]\
                ['path'][path]['mroute_int'] = mroute_int
                continue
        
        return ipv6_multicast_dict

# =================================================================
#  schema for show forwarding distribution multicast route vrf all
# ================================================================
class ShowForwardingDistributionMulticastRouteSchema(MetaParser):
    """Schema for:
        show forwarding distribution multicast route
        show forwarding distribution multicast route vrf <vrf>
        show forwarding distribution multicast route vrf all"""

    schema = {
        "distribution": {
            "multicast": {
                "route": {
                    "vrf": {
                        Any(): {
                            "address_family": {
                                Any(): {
                                    "num_groups": int,
                                    Optional("gaddr"): {
                                        Any(): {
                                            "grp_len": int,
                                            "saddr": {
                                                Any(): {
                                                    "rpf_ifname": str,
                                                    Optional("src_len"): int,
                                                    Optional("flags"): str,
                                                    "rcv_packets": int,
                                                    "rcv_bytes": int,
                                                    "num_of_oifs": int,
                                                    Optional("oifs"): {
                                                        "oif_index": int,
                                                        Any(): {
                                                            Optional('oif'): str,
                                                            Optional("encap"): str,
                                                            Optional("mem_l2_ports"): str,
                                                            Optional("l2_oiflist_index"): int,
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
        }
    }


# =================================================================
#  Parser for show forwarding distribution multicast route vrf all
# =================================================================
class ShowForwardingDistributionMulticastRoute(ShowForwardingDistributionMulticastRouteSchema):
    """parser for:
        show forwarding distribution multicast route
        show forwarding distribution multicast route vrf <vrf>
        show forwarding distribution multicast route vrf all"""
    cli_command = ['show forwarding distribution multicast route vrf {vrf}',
                   'show forwarding distribution multicast route']
    exclude = [
        'flags',
        'oif_index',
        'num_of_oifs',
        'oifs']

    def cli(self, vrf="", output=None):
        # finding vrf names
        vrf_dict = {}

        if vrf:
            if vrf == 'all':
                showparser = ShowVrf(device=self.device)
                vrfs_list = showparser.parse()
                for vrf_name in vrfs_list['vrfs'].keys():
                    vrf_id = vrfs_list['vrfs'][vrf_name]['vrf_id']
                    vrf_dict.update({vrf_id: vrf_name})

            cmd = self.cli_command[0].format(vrf=vrf)
        else:
            vrf = 'default'
            cmd = self.cli_command[1]

        if output is None:
            out = self.device.execute(cmd)
        else:
            out = output

        result_dict = {}

        # IPv4 Multicast Routing Table for table-id: 1
        # IPv4 Multicast Routing Table for table-id: 0x3
        p1 = re.compile(r'^\s*IPv4 +Multicast +Routing +Table +for +table\-id: +(?P<vrf_id>(?!wildcard)[\S]+)$')

        # Total number of groups: 5
        p2 = re.compile(r'^\s*Total +number +of +groups: +(?P<total_number_group>[\d]+)$')

        #  (*, 224.0.0.0/4), RPF Interface: NULL, flags: D
        #  (*, 231.100.1.1/32), RPF Interface: Ethernet1/2, flags: GLd
        p3 = re.compile(r'^\s*\((?P<saddr>[\w\/\.\*]+), +(?P<gaddr>[\w\/\.]+)\), +RPF +Interface:'
               r' +(?P<rpf_ifname>[\w\/\-]+), flags:( +(?P<flags>[\w]+))?$')

        #   Received Packets: 0 Bytes: 0
        p4 = re.compile(r'^\s*Received +Packets: +(?P<rcv_packets>[\d]+) +Bytes: +(?P<rcv_bytes>[\d]+)$')

        #   Number of Outgoing Interfaces: 0
        p5 = re.compile(r'^\s*Number +of +Outgoing +Interfaces: +(?P<num_of_oifs>[\d]+)$')

        #   Null Outgoing Interface List
        p6 = re.compile(r'^\s*Null +Outgoing +Interface +List$')

        #   Outgoing Interface List Index: 30
        p7 = re.compile(r'^\s*Outgoing +Interface +List +Index: +(?P<oif_index>[\d]+)$')

        #    nve1
        #    Vlan100 (Vxlan Encap)
        p8 = re.compile(r'^(?P<space>\s{6})(?P<oif>[\w\-\/]+)( +\((?P<encap>[\w]+)( +Encap)?\))?$')

        #     ( Mem L2 Ports: nve1 )
        #     ( Mem L2 Ports: port-channel1 nve1 )
        p9 = re.compile(r'\s*\( +Mem +L2 +Ports: +(?P<mem_l2_ports>[\w\s\-\/]+) +\)$')

        #     l2_oiflist_index: 19
        p10 = re.compile(r'\s*l2_oiflist_index: +(?P<l2_oiflist_index>[\d]+)$')

        for line in out.splitlines():
            if line:
                line = line.rstrip()
            else:
                continue

            m = p1.match(line)
            if m:
                group = m.groupdict()
                try:
                    vrfId = int(group['vrf_id'])
                except:
                    vrfId = int(group['vrf_id'],16)

                if vrf_dict:
                    for vrf_id, vrf_name in vrf_dict.items():
                        if vrf_id == vrfId:
                            vrf = vrf_name

                address_family_dict = result_dict.setdefault('distribution', {}).\
                    setdefault('multicast', {}).\
                    setdefault('route', {}).setdefault('vrf', {}).\
                    setdefault(vrf, {}).setdefault('address_family', {}).setdefault('ipv4', {})
                continue

            m = p2.match(line)
            if m:
                group = m.groupdict()
                address_family_dict.update({'num_groups': int(group['total_number_group'])})
                continue

            m = p3.match(line)
            if m:
                group = m.groupdict()
                gaddr = group['gaddr']
                gaddr_dict = address_family_dict.setdefault('gaddr', {}).setdefault(gaddr, {})
                splited_gaddr = ""
                if '/' in gaddr:
                    splited_gaddr = int(gaddr.split('/')[1])

                gaddr_dict.update({'grp_len': splited_gaddr})

                saddr =group['saddr']
                saddr_dict = gaddr_dict.setdefault('saddr', {}).setdefault(saddr, {})
                if '/' in saddr:
                    saddr_dict.update({'src_len': int(saddr.split('/')[1])})
                saddr_dict.update({'rpf_ifname': group['rpf_ifname']})
                if group['flags']:
                    saddr_dict.update({'flags': group['flags']})
                continue

            m = p4.match(line)
            if m:
                group = m.groupdict()
                saddr_dict.update({k:int(v) for k,v in group.items()})
                continue

            m = p5.match(line)
            if m:
                group = m.groupdict()
                saddr_dict.update({'num_of_oifs': int(group['num_of_oifs'])})
                continue

            m = p7.match(line)
            if m:
                group = m.groupdict()
                oif_dict = saddr_dict.setdefault('oifs', {})
                oif_dict.update({'oif_index': int(group['oif_index'])})
                continue

            m = p8.match(line)
            if m:
                group = m.groupdict()
                sub_oif_dict = oif_dict.setdefault(group['oif'], {})
                sub_oif_dict.update({'oif': group['oif']})
                if group['encap']:
                    sub_oif_dict.update({'encap': group['encap'].lower()})
                continue

            m = p9.match(line)
            if m:
                group = m.groupdict()
                sub_oif_dict.update({'mem_l2_ports': group['mem_l2_ports']})
                continue

            m = p10.match(line)
            if m:
                group = m.groupdict()
                sub_oif_dict.update({'l2_oiflist_index': int(group['l2_oiflist_index'])})
                continue

        return result_dict


# ========================================================================
#  Schema for show forwarding distribution ipv6 multicast route
# ========================================================================
class ShowForwardingDistributionIpv6MulticastRouteSchema(MetaParser):
    """Schema for show forwarding distribution ipv6 multicast route"""

    schema = {
        'distribution': {
            'multicast': {
                'route': {
                    'vrf': {
                        Any(): {
                            'address_family': {
                                Any(): {
                                    'table_id': str,
                                    'num_groups': int,
                                    Optional('legend'): {
                                        Any(): str,
                                    },
                                    Optional('gaddr'): {
                                        Any(): {
                                            'grp_len': int,
                                            'saddr': {
                                                Any(): {
                                                    Optional('src_len'): int,
                                                    Optional('rpf_ifname'): str,
                                                    Optional(
                                                        'bidir_rp_ordinal'
                                                    ): int,
                                                    Optional('flags'): str,
                                                    'rcv_packets': int,
                                                    'rcv_bytes': int,
                                                    'num_of_oifs': int,
                                                    Optional('oifs'): {
                                                        'oif_index': int,
                                                        Any(): {
                                                            Optional(
                                                                'oif'
                                                            ): str,
                                                        },
                                                    },
                                                },
                                            },
                                        },
                                    },
                                },
                            },
                        },
                    },
                },
            },
        },
    }


# ========================================================================
#  Parser for show forwarding distribution ipv6 multicast route
# ========================================================================
class ShowForwardingDistributionIpv6MulticastRoute(
    ShowForwardingDistributionIpv6MulticastRouteSchema
):
    """Parser for show forwarding distribution ipv6 multicast route"""

    cli_command = 'show forwarding distribution ipv6 multicast route'

    def cli(self, command, output=None, **kwargs):
        if output is None:
            output = self.device.execute(command)

        ret_dict = {}
        vrf = 'default'
        address_family = 'ipv6'
        address_family_dict = None
        saddr_dict = None
        oif_dict = None

        # IPv6 Multicast Routing table table-id:0x80000001
        p1 = re.compile(r'^IPv6 +Multicast +Routing +table +table-id:(?P<table_id>\S+)$')

        # Total number of groups: 17
        p2 = re.compile(r'^Total +number +of +groups: +(?P<num_groups>\d+)$')

        # C = Control Route
        # Nf = VPC None-Forwarder
        p3 = re.compile(r'^(?P<flag>\S+) += +(?P<description>[^\r\n]+)$')

        # (*, ff05::2/128), RPF Interface: NULL, flags: DG
        # (*, ff1e::/64), Bidir RP-Ordinal: 9, flags:
        p4 = re.compile(
            r'^\((?P<saddr>\*|[0-9a-fA-F:]+/(?P<src_len>\d+)), +'
            r'(?P<gaddr>[0-9a-fA-F:]+/(?P<grp_len>\d+))\), +'
            r'(?:(?:RPF +Interface: +(?P<rpf_ifname>\S+))|'
            r'(?:Bidir +RP-Ordinal: +(?P<bidir_rp_ordinal>\d+))), +'
            r'flags: *(?P<flags>\S*)$'
        )

        # Received Packets: 0 Bytes: 0
        p5 = re.compile(
            r'^Received +Packets: +(?P<rcv_packets>\d+) +'
            r'Bytes: +(?P<rcv_bytes>\d+)$'
        )

        # Number of Outgoing Interfaces: 1
        p6 = re.compile(r'^Number +of +Outgoing +Interfaces: +(?P<num_of_oifs>\d+)$')

        # Null Outgoing Interface List
        p7 = re.compile(r'^Null +Outgoing +Interface +List$')

        # Outgoing Interface List Index: 1
        p8 = re.compile(r'^Outgoing +Interface +List +Index: +(?P<oif_index>\d+)$')

        # Ethernet1/8
        p9 = re.compile(r'^(?P<oif>[\w\/\.\-:]+)$')

        for line in output.splitlines():
            line = line.strip()
            if not line:
                continue

            # IPv6 Multicast Routing table table-id:0x80000001
            m = p1.match(line)
            if m:
                groups = m.groupdict()
                address_family_dict = ret_dict.setdefault('distribution', {}) \
                    .setdefault('multicast', {}) \
                    .setdefault('route', {}) \
                    .setdefault('vrf', {}) \
                    .setdefault(vrf, {}) \
                    .setdefault('address_family', {}) \
                    .setdefault(address_family, {})
                address_family_dict['table_id'] = groups['table_id']
                continue

            # Total number of groups: 17
            m = p2.match(line)
            if m and address_family_dict is not None:
                groups = m.groupdict()
                address_family_dict['num_groups'] = int(groups['num_groups'])
                continue

            # C = Control Route
            # Nf = VPC None-Forwarder
            m = p3.match(line)
            if m and address_family_dict is not None:
                groups = m.groupdict()
                address_family_dict.setdefault('legend', {})[
                    groups['flag']
                ] = groups['description']
                continue

            # (*, ff05::2/128), RPF Interface: NULL, flags: DG
            # (*, ff1e::/64), Bidir RP-Ordinal: 9, flags:
            m = p4.match(line)
            if m and address_family_dict is not None:
                groups = m.groupdict()
                oif_dict = None
                gaddr_dict = address_family_dict.setdefault('gaddr', {}) \
                    .setdefault(groups['gaddr'], {})
                gaddr_dict['grp_len'] = int(groups['grp_len'])

                saddr_dict = gaddr_dict.setdefault('saddr', {}) \
                    .setdefault(groups['saddr'], {})
                if groups['src_len']:
                    saddr_dict['src_len'] = int(groups['src_len'])
                if groups['rpf_ifname']:
                    saddr_dict['rpf_ifname'] = groups['rpf_ifname']
                if groups['bidir_rp_ordinal']:
                    saddr_dict['bidir_rp_ordinal'] = int(
                        groups['bidir_rp_ordinal']
                    )
                if groups['flags']:
                    saddr_dict['flags'] = groups['flags']
                continue

            # Received Packets: 0 Bytes: 0
            m = p5.match(line)
            if m and saddr_dict is not None:
                groups = m.groupdict()
                saddr_dict['rcv_packets'] = int(groups['rcv_packets'])
                saddr_dict['rcv_bytes'] = int(groups['rcv_bytes'])
                continue

            # Number of Outgoing Interfaces: 1
            m = p6.match(line)
            if m and saddr_dict is not None:
                groups = m.groupdict()
                saddr_dict['num_of_oifs'] = int(groups['num_of_oifs'])
                continue

            # Null Outgoing Interface List
            m = p7.match(line)
            if m:
                oif_dict = None
                continue

            # Outgoing Interface List Index: 1
            m = p8.match(line)
            if m and saddr_dict is not None:
                groups = m.groupdict()
                oif_dict = saddr_dict.setdefault('oifs', {})
                oif_dict['oif_index'] = int(groups['oif_index'])
                continue

            # Ethernet1/8
            m = p9.match(line)
            if m and oif_dict is not None:
                groups = m.groupdict()
                oif_dict.setdefault(groups['oif'], {})['oif'] = groups['oif']
                continue

        return ret_dict


# ===================================
# Parser for 'show ip mroute summary vrf all'
# ===================================

class ShowIpMrouteSummarySchema(MetaParser):
    """Schema for:
        show ip mroute summary
        show ip mroute summary count
        show ip mroute <group> summary
        show ip mroute summary vrf <vrf>
        show ip mroute summary vrf all"""

    schema = {
        'vrf': {
            Any(): {
                'address_family': {
                    Any(): {
                        'count_multicast_starg': int,
                        'count_multicast_sg': int,
                        'count_multicast_starg_prefix': int,
                        'count_multicast_total': int,
                        'group_count': int,
                        'avg_source_per_group': float,
                        Optional('groups'): {
                            Any(): {
                                'source_count': int,
                                'source': {
                                    Any(): {
                                        'packets': int,
                                        'bytes': int,
                                        'aps': int,
                                        'pps': int,
                                        'bitrate': float,
                                        'bitrate_unit': str,
                                        'oifs': int
                                    },
                                },
                            }
                        },
                    },
                }
            },
        }
    }


class ShowIpMrouteSummary(ShowIpMrouteSummarySchema):
    """parser for:
        show ip mroute summary
        show ip mroute summary count
        show ip mroute <group> summary
        show ip mroute summary vrf <vrf>
        show ip mroute summary vrf all"""

    cli_command = ['show ip mroute summary vrf {vrf}',
                   'show ip mroute summary',
                   'show ip mroute summary count',
                   'show ip mroute {group} summary']

    def cli(self, command='', vrf="default", output=None, group=None, **kwargs):
        if command:
            cmd = command
        elif group:
            cmd = self.cli_command[3].format(group=group)
        elif vrf != 'default':
            cmd = self.cli_command[0].format(vrf=vrf)
        else:
            cmd = self.cli_command[1]

        if output is None:
            out = self.device.execute(cmd)
        else:
            out = output

        mroute_dict = {}
        address_family_dict = None
        group_dict = None
        # IP Multicast Routing Table for VRF "vxlan-1001"
        # IP Multicast Routing Table for VRF default
        p1 = re.compile(r'^(?P<address_family>[Ii][Pp]) +[mM]ulticast +[rR]outing +'
                         r'[tT]able +for +VRF +(?:"(?P<vrf_quoted>[^"]+)"|'
                         r'(?P<vrf>\S+))$')
        # Total number of (*,G) routes: 34
        p2 = re.compile(r'^\s*Total +number +of +\(\*,G\) +routes:'
                         r' +(?P<count>[0-9]+)$')
        # Total number of (S,G) routes: 17
        p3 = re.compile(r'^\s*Total +number +of +\(S,G\) +routes:'
                         r' +(?P<count>[0-9]+)$')
        # Total number of routes: 51
        p4 = re.compile(r'^\s*Total +number +of +routes:'
                         r' +(?P<count>[0-9]+)$')
        # Total number of (*,G-prefix) routes: 0
        p5 = re.compile(r'^\s*Total +number +of +\(\*,G-prefix\) +routes:'
                         r' +(?P<count>[0-9]+)$')
        # Group count: 41, rough average sources per group: 3.0
        p6 = re.compile(r'^\s*Group +count: +(?P<count>[0-9]+),'
                        r' +rough +average +sources +per +group: +(?P<avg_count>[0-9.]+)$')
        # Group: 225.0.0.2/32, Source count: 3
        p7 = re.compile(r'^\s*Group: +(?P<group_ip>\S+), +Source count: +(?P<src_count>[0-9]+)$')
        # 100.100.100.5   1743         88893           51    0         27.200  bps  1
        # (*,G)           0            0               0     0         0.000   bps  2
        p8 = re.compile(r'^\s*(?P<source>\S+) +(?P<packets>[0-9]+) +(?P<bytes>[0-9]+) +(?P<aps>[0-9]+) +(?P<pps>[0-9]+) +'
                        r'(?P<bitrate>[0-9.]+) +(?P<bitrate_unit>[kmgt]?bps) +(?P<oifs>[0-9]+)$')

        for line in out.splitlines():
            line = line.strip()
            if not line:
                continue

            # IP Multicast Routing Table for VRF "vxlan-1001"
            # IP Multicast Routing Table for VRF default
            m = p1.match(line)
            if m:
                groups = m.groupdict()
                vrf = groups.get('vrf_quoted') or groups['vrf']
                address_family = groups['address_family'].lower()
                address_family += 'v4'
                address_family_dict = mroute_dict.setdefault('vrf', {}). \
                    setdefault(vrf, {}). \
                    setdefault('address_family', {}). \
                    setdefault(address_family, {})
                continue

            # Total number of (*,G) routes: 34
            m = p2.match(line)
            if m and address_family_dict is not None:
                count_multicast_starg = m.groupdict()['count']
                address_family_dict.setdefault(
                    'count_multicast_starg',
                    int(count_multicast_starg))
                continue

            # Total number of (S,G) routes: 17
            m = p3.match(line)
            if m and address_family_dict is not None:
                count_multicast_sg = m.groupdict()['count']
                address_family_dict.setdefault(
                    'count_multicast_sg',
                    int(count_multicast_sg))
                continue

            # Total number of routes: 51
            m = p4.match(line)
            if m and address_family_dict is not None:
                count_multicast_total = m.groupdict()['count']
                address_family_dict.setdefault(
                    'count_multicast_total',
                    int(count_multicast_total))
                continue

            # Total number of (*,G-prefix) routes: 0
            m = p5.match(line)
            if m and address_family_dict is not None:
                count_multicast_starg_prefix = m.groupdict()['count']
                address_family_dict.setdefault(
                    'count_multicast_starg_prefix',
                    int(count_multicast_starg_prefix))
                continue

            # Group count: 41, rough average sources per group: 3.0
            m = p6.match(line)
            if m and address_family_dict is not None:
                groups = m.groupdict()
                address_family_dict.setdefault(
                    'group_count',
                    int(groups['count']))
                address_family_dict.setdefault(
                    'avg_source_per_group',
                    float(groups['avg_count']))
                continue

            # Group: 225.0.0.2/32, Source count: 3
            m = p7.match(line)
            if m and address_family_dict is not None:
                groups = m.groupdict()
                group_ip = groups['group_ip']
                source_count = groups['src_count']
                group_dict = address_family_dict.setdefault('groups', {}). \
                    setdefault(group_ip, {})
                group_dict.update({'source_count': int(source_count)})
                continue

            # 100.100.100.5   1743         88893           51    0         27.200  bps  1
            # (*,G)           0            0               0     0         0.000   bps  2
            m = p8.match(line)
            if m and group_dict is not None:
                # Capture the values
                groups = m.groupdict()
                bitrate_value = float(groups['bitrate'])
                bitrate_unit = groups['bitrate_unit']

                # Convert to bps
                conversion_factors = {
                    'bps': 1,
                    'kbps': 1000,
                    'mbps': 1000000,
                    'gbps': 1000000000,
                    'tbps': 1000000000000
                }

                bitrate_in_bps = bitrate_value * conversion_factors.get(bitrate_unit, 1)

                src_dict = group_dict.setdefault('source', {}). \
                    setdefault(groups['source'], {})
                src_dict.update({
                    'packets': int(groups['packets']),
                    'bytes': int(groups['bytes']),
                    'aps': int(groups['aps']),
                    'pps': int(groups['pps']),
                    'bitrate': bitrate_in_bps,
                    'bitrate_unit': 'bps',
                    'oifs': int(groups['oifs'])})
                continue
        return mroute_dict


# ===================================
# Parser for 'show ip mroute detail'
# ===================================

class ShowIpMrouteDetailSchema(MetaParser):
    """Schema for show ip mroute detail"""

    schema = {
        'vrf': {
            Any(): {
                'address_family': {
                    Any(): {
                        'count_multicast_total': int,
                        'count_multicast_starg': int,
                        'count_multicast_sg': int,
                        'count_multicast_starg_prefix': int,
                        Optional('multicast_group'): {
                            Any(): {
                                Optional('source_address'): {
                                    Any(): {
                                        'uptime': str,
                                        Optional('client_count'): {
                                            Any(): int,
                                        },
                                        Optional('data_created'): str,
                                        Optional('statistics'): {
                                            Optional('packets'): int,
                                            Optional('bytes'): int,
                                            Optional('bitrate'): float,
                                            Optional('bitrate_unit'): str,
                                            Optional('flow_status'): str,
                                        },
                                        Optional('incoming_interface_list'): ListOf(
                                            {
                                                Optional('interface'): str,
                                                Optional('uptime'): str,
                                                Optional('internal'): bool,
                                            }
                                        ),
                                        Optional('oil_count'): int,
                                        Optional('outgoing_interface_list'): ListOf(
                                            {
                                                Optional('interface'): str,
                                                Optional('oil_uptime'): str,
                                                Optional('oil_flags'): str,
                                                Optional('flag'): str,
                                            }
                                        ),
                                    },
                                },
                            },
                        },
                    },
                },
            },
        },
    }


class ShowIpMrouteDetail(ShowIpMrouteDetailSchema):
    """Parser for show ip mroute detail"""

    cli_command = 'show ip mroute detail'

    exclude = [
        'incoming_interface_list',
        'oil_count',
        'outgoing_interface_list',
        'oil_uptime',
        'uptime',
    ]

    def cli(self, command, output=None):
        if output is None:
            output = self.device.execute(command)

        ret_dict = {}
        address_family_dict = None
        route_dict = None

        # IP Multicast Routing Table for VRF "default"
        p1 = re.compile(
            r'^(?P<address_family>[Ii][Pp]) +[mM]ulticast +[rR]outing +'
            r'[tT]able +for +VRF +"(?P<vrf>[^"]+)"$'
        )

        # Total number of routes: 701
        p2 = re.compile(r'^Total +number +of +routes: +(?P<count>[0-9]+)$')

        # Total number of (*,G) routes: 0
        p3 = re.compile(
            r'^Total +number +of +\(\*,G\) +routes: +(?P<count>[0-9]+)$'
        )

        # Total number of (S,G) routes: 700
        p4 = re.compile(
            r'^Total +number +of +\(S,G\) +routes: +(?P<count>[0-9]+)$'
        )

        # Total number of (*,G-prefix) routes: 1
        p5 = re.compile(
            r'^Total +number +of +\(\*,G-prefix\) +routes: +(?P<count>[0-9]+)$'
        )

        # (192.205.38.2/32, 224.1.24.0/32), uptime: 13:03:24, nbm(5) pim(0) ip(0)
        p6 = re.compile(
            r'^\((?P<source_address>[0-9\.\*\/]+), +'
            r'(?P<multicast_group>[a-zA-Z0-9\.\/\:]+)\), +uptime: +'
            r'(?P<uptime>[0-9a-zA-Z\:\.]+), +'
            r'(?P<client_counts>[a-zA-Z0-9\(\) ]+)$'
        )

        # nbm(5)
        p7 = re.compile(r'(?P<client>[a-zA-Z]+)\((?P<count>[0-9]+)\)')

        # Data Created: No
        p8 = re.compile(r'^Data +Created: +(?P<data_created>\S+)$')

        # Stats: 3122/159222 [Packets/Bytes], 27.200  bps
        p9 = re.compile(
            r'^Stats: +(?P<packets>[0-9]+)\/(?P<bytes>[0-9]+) +'
            r'\[Packets\/Bytes\], +(?P<bitrate>[0-9\.]+) +'
            r'(?P<bitrate_unit>[kKmMgGtT]?bps)$'
        )

        # Stats: Active Flow
        p10 = re.compile(r'^Stats: +(?P<flow_status>[A-Za-z][A-Za-z ]+)$')

        # Incoming interface: Ethernet1/51, uptime: 13:03:24, internal
        p11 = re.compile(
            r'^Incoming +interface: +(?P<incoming_interface>[a-zA-Z0-9\/\-\.]+), +'
            r'uptime: +(?P<uptime>[0-9a-zA-Z\:\.]+)'
            r'(?:, +(?P<internal>internal))?$'
        )

        # Outgoing interface list: (count: 5)
        p12 = re.compile(
            r'^Outgoing +interface +list: +\(count: +(?P<oil_count>[0-9]+)\)$'
        )

        # Ethernet1/39, uptime: 13:03:24, nbm
        p13 = re.compile(
            r'^(?P<outgoing_interface>[a-zA-Z0-9\/\.\-]+), +uptime: +'
            r'(?P<oil_uptime>[a-zA-Z0-9\:]+), +'
            r'(?P<oil_flags>[a-zA-Z0-9\,\.\(\) ]+?)'
            r'(?:, +\((?P<flag>[\S\s]+)\))?$'
        )

        for line in output.splitlines():
            line = line.strip()
            if not line:
                continue

            # IP Multicast Routing Table for VRF "default"
            m = p1.match(line)
            if m:
                groups = m.groupdict()
                address_family = groups['address_family'].lower() + 'v4'
                address_family_dict = ret_dict.setdefault('vrf', {}) \
                    .setdefault(groups['vrf'], {}) \
                    .setdefault('address_family', {}) \
                    .setdefault(address_family, {})
                route_dict = None
                continue

            # Total number of routes: 701
            m = p2.match(line)
            if m and address_family_dict is not None:
                address_family_dict['count_multicast_total'] = int(m.group('count'))
                continue

            # Total number of (*,G) routes: 0
            m = p3.match(line)
            if m and address_family_dict is not None:
                address_family_dict['count_multicast_starg'] = int(m.group('count'))
                continue

            # Total number of (S,G) routes: 700
            m = p4.match(line)
            if m and address_family_dict is not None:
                address_family_dict['count_multicast_sg'] = int(m.group('count'))
                continue

            # Total number of (*,G-prefix) routes: 1
            m = p5.match(line)
            if m and address_family_dict is not None:
                address_family_dict['count_multicast_starg_prefix'] = int(
                    m.group('count')
                )
                continue

            # (192.205.38.2/32, 224.1.24.0/32), uptime: 13:03:24, nbm(5) pim(0) ip(0)
            m = p6.match(line)
            if m and address_family_dict is not None:
                groups = m.groupdict()
                route_dict = address_family_dict.setdefault('multicast_group', {}) \
                    .setdefault(groups['multicast_group'], {}) \
                    .setdefault('source_address', {}) \
                    .setdefault(groups['source_address'], {})
                route_dict['uptime'] = groups['uptime']

                client_count_dict = route_dict.setdefault('client_count', {})
                # nbm(5)
                for client_match in p7.finditer(groups['client_counts']):
                    client_groups = client_match.groupdict()
                    client_count_dict[client_groups['client']] = int(
                        client_groups['count']
                    )
                continue

            # Data Created: No
            m = p8.match(line)
            if m and route_dict is not None:
                route_dict['data_created'] = m.group('data_created')
                continue

            # Stats: 3122/159222 [Packets/Bytes], 27.200  bps
            m = p9.match(line)
            if m and route_dict is not None:
                groups = m.groupdict()
                statistics_dict = route_dict.setdefault('statistics', {})
                statistics_dict.update({
                    'packets': int(groups['packets']),
                    'bytes': int(groups['bytes']),
                    'bitrate': float(groups['bitrate']),
                    'bitrate_unit': groups['bitrate_unit'].lower(),
                })
                continue

            # Stats: Active Flow
            m = p10.match(line)
            if m and route_dict is not None:
                statistics_dict = route_dict.setdefault('statistics', {})
                statistics_dict['flow_status'] = m.group('flow_status')
                continue

            # Incoming interface: Ethernet1/51, uptime: 13:03:24, internal
            m = p11.match(line)
            if m and route_dict is not None:
                groups = m.groupdict()
                incoming_dict = {
                    'interface': Common.convert_intf_name(
                        groups['incoming_interface']
                    ),
                    'uptime': groups['uptime'],
                }
                if groups.get('internal'):
                    incoming_dict['internal'] = True
                route_dict.setdefault('incoming_interface_list', []).append(
                    incoming_dict
                )
                continue

            # Outgoing interface list: (count: 5)
            m = p12.match(line)
            if m and route_dict is not None:
                route_dict['oil_count'] = int(m.group('oil_count'))
                continue

            # Ethernet1/39, uptime: 13:03:24, nbm
            m = p13.match(line)
            if m and route_dict is not None:
                groups = m.groupdict()
                outgoing_dict = {
                    'interface': Common.convert_intf_name(
                        groups['outgoing_interface']
                    ),
                    'oil_uptime': groups['oil_uptime'],
                    'oil_flags': ' '.join(sorted(groups['oil_flags'].split())),
                }
                if groups.get('flag'):
                    outgoing_dict['flag'] = groups['flag']
                route_dict.setdefault('outgoing_interface_list', []).append(
                    outgoing_dict
                )
                continue

        return ret_dict


# ======================================
# Parser for 'show ip mroute sr umnat'
# ======================================

class ShowIpMrouteSrUmnatSchema(MetaParser):
    """Schema for show ip mroute sr umnat"""

    schema = {
        'vrf': {
            Any(): {
                'address_family': {
                    Any(): {
                        Optional('multicast_group'): {
                            Any(): {
                                Optional('source_address'): {
                                    Any(): {
                                        'translation': {
                                            'source_address': str,
                                            'multicast_group': str,
                                            'protocol': str,
                                            'udp_source_port': int,
                                            'udp_destination_port': int,
                                        },
                                        'oil_count': int,
                                        Optional('outgoing_interface_list'): ListOf(
                                            {
                                                'interface': str,
                                                'oil_uptime': str,
                                                'oil_flags': str,
                                            }
                                        ),
                                        Optional('chained_translations'): ListOf(
                                            {
                                                'source_address': str,
                                                'multicast_group': str,
                                                'outgoing_interface': str,
                                            }
                                        ),
                                    },
                                },
                            },
                        },
                    },
                },
            },
        },
    }


class ShowIpMrouteSrUmnat(ShowIpMrouteSrUmnatSchema):
    """Parser for show ip mroute sr umnat"""

    cli_command = 'show ip mroute sr umnat'

    exclude = [
        'oil_count',
        'oil_uptime',
    ]

    def cli(self, command, output=None):
        if output is None:
            output = self.device.execute(command)

        ret_dict = {}
        route_dict = None
        vrf = None
        address_family = None

        # IP Multicast Routing Table for VRF "default"
        p1 = re.compile(
            r'^(?P<address_family>\S+) +[mM]ulticast +[rR]outing +'
            r'[tT]able +for +VRF +"(?P<vrf>[^"]+)"$'
        )

        # (21.1.1.1/32, 1.2.3.4/32)
        p2 = re.compile(
            r'^\((?P<source_address>[0-9\.\*\/]+), +'
            r'(?P<multicast_group>[0-9\.\/]+)\)$'
        )

        # SR: (57.1.1.51/32, 227.1.1.1/32) udp src: 1000, udp dst : 500
        p3 = re.compile(
            r'^SR: +\((?P<source_address>[0-9\.\*\/]+), +'
            r'(?P<multicast_group>[0-9\.\/]+)\) +(?P<protocol>udp) +'
            r'src: +(?P<udp_source_port>[0-9]+), +udp +dst *: +'
            r'(?P<udp_destination_port>[0-9]+)$'
        )

        # Outgoing interface list: (count: 1)
        p4 = re.compile(
            r'^Outgoing +interface +list: +\(count: +(?P<oil_count>[0-9]+)\)$'
        )

        # loopback100, uptime: 1d01h, static
        p5 = re.compile(
            r'^(?P<outgoing_interface>[a-zA-Z0-9\/\.\-]+), +'
            r'uptime: +(?P<oil_uptime>[0-9a-zA-Z\:\.]+), +'
            r'(?P<oil_flags>[a-zA-Z0-9\(\)\. ]+)$'
        )

        # SR: (21.1.1.2, 229.1.1.1) OIF: Ethernet1/7
        p6 = re.compile(
            r'^SR: +\((?P<source_address>[0-9\.\*\/]+), +'
            r'(?P<multicast_group>[0-9\.\/]+)\) +OIF: +'
            r'(?P<outgoing_interface>[a-zA-Z0-9\/\.\-]+)$'
        )

        for line in output.splitlines():
            line = line.strip()
            if not line:
                continue

            # IP Multicast Routing Table for VRF "default"
            m = p1.match(line)
            if m:
                groups = m.groupdict()
                vrf = groups['vrf']
                address_family = groups['address_family'].lower() + 'v4'
                route_dict = None
                continue

            # (21.1.1.1/32, 1.2.3.4/32)
            m = p2.match(line)
            if m and vrf is not None and address_family is not None:
                groups = m.groupdict()
                route_dict = ret_dict.setdefault('vrf', {}) \
                    .setdefault(vrf, {}) \
                    .setdefault('address_family', {}) \
                    .setdefault(address_family, {}) \
                    .setdefault('multicast_group', {}) \
                    .setdefault(groups['multicast_group'], {}) \
                    .setdefault('source_address', {}) \
                    .setdefault(groups['source_address'], {})
                continue

            if line in ('Translation:', 'Chained translations:'):
                continue

            # SR: (57.1.1.51/32, 227.1.1.1/32) udp src: 1000, udp dst : 500
            m = p3.match(line)
            if m and route_dict is not None:
                groups = m.groupdict()
                route_dict['translation'] = {
                    'source_address': groups['source_address'],
                    'multicast_group': groups['multicast_group'],
                    'protocol': groups['protocol'],
                    'udp_source_port': int(groups['udp_source_port']),
                    'udp_destination_port': int(groups['udp_destination_port']),
                }
                continue

            # Outgoing interface list: (count: 1)
            m = p4.match(line)
            if m and route_dict is not None:
                groups = m.groupdict()
                route_dict['oil_count'] = int(groups['oil_count'])
                continue

            # loopback100, uptime: 1d01h, static
            m = p5.match(line)
            if m and route_dict is not None:
                groups = m.groupdict()
                outgoing_dict = {
                    'interface': Common.convert_intf_name(
                        groups['outgoing_interface']
                    ),
                    'oil_uptime': groups['oil_uptime'],
                    'oil_flags': ' '.join(sorted(groups['oil_flags'].split())),
                }
                route_dict.setdefault('outgoing_interface_list', []).append(
                    outgoing_dict
                )
                continue

            # SR: (21.1.1.2, 229.1.1.1) OIF: Ethernet1/7
            m = p6.match(line)
            if m and route_dict is not None:
                groups = m.groupdict()
                chained_dict = {
                    'source_address': groups['source_address'],
                    'multicast_group': groups['multicast_group'],
                    'outgoing_interface': Common.convert_intf_name(
                        groups['outgoing_interface']
                    ),
                }
                route_dict.setdefault('chained_translations', []).append(
                    chained_dict
                )
                continue

        return ret_dict

# ===================================
# Parser for 'show ipv6 mroute summary vrf all'
# ===================================

class ShowIpv6MrouteSummarySchema(MetaParser):
    """Schema for:
        show ipv6 mroute summary
        show ipv6 mroute summary count
        show ipv6 mroute summary vrf <vrf>
        show ipv6 mroute summary vrf all"""

    schema = {
        'vrf': {
            Any(): {
                'address_family': {
                    Any(): {
                        'count_multicast_starg': int,
                        'count_multicast_sg': int,
                        'count_multicast_starg_prefix': int,
                        'count_multicast_total': int,
                        'group_count': int,
                        'avg_source_per_group': float,
                        Optional('groups'): {
                            Any(): {
                                'source_count': int,
                                'source': {
                                    Any(): {
                                        'packets': int,
                                        'bytes': int,
                                        'aps': int,
                                        'pps': int,
                                        'bitrate': float,
                                        'bitrate_unit': str,
                                        'oifs': int
                                    },
                                },
                            }
                        },
                    },
                }
            },
        }
    }


class ShowIpv6MrouteSummary(ShowIpv6MrouteSummarySchema):
    """parser for:
        show ipv6 mroute summary
        show ipv6 mroute summary count
        show ipv6 mroute summary vrf <vrf>
        show ipv6 mroute summary vrf all"""

    cli_command = ['show ipv6 mroute summary vrf {vrf}',
                   'show ipv6 mroute summary',
                   'show ipv6 mroute summary count']

    def cli(self, vrf="default", output=None, command=''):
        if command:
            cmd = command
        elif vrf != 'default':
            cmd = self.cli_command[0].format(vrf=vrf)
        else:
            cmd = self.cli_command[1]

        if output is None:
            out = self.device.execute(cmd)
        else:
            out = output

        mroute_dict = {}
        # IPv6 Multicast Routing Table for VRF "default"
        p1 = re.compile(r'^\s*(?P<address_family>[\w\W]+) [mM]ulticast'
                         r' +[rR]outing +[tT]able +for +VRF '
                         r'+(?P<vrf>\S+)$')
        # Total number of (*,G) routes: 34
        p2 = re.compile(r'^\s*Total +number +of +\(\*,G\) +routes:'
                         r' +(?P<count>[0-9]+)$')
        # Total number of (S,G) routes: 17
        p3 = re.compile(r'^\s*Total +number +of +\(S,G\) +routes:'
                         r' +(?P<count>[0-9]+)$')
        # Total number of routes: 51
        p4 = re.compile(r'^\s*Total +number +of +routes:'
                         r' +(?P<count>[0-9]+)$')
        # Total number of (*,G-prefix) routes: 0
        p5 = re.compile(r'^\s*Total +number +of +\(\*,G-prefix\) +routes:'
                         r' +(?P<count>[0-9]+)$')
        # Group count: 41, rough average sources per group: 3.0
        p6 = re.compile(r'^\s*Group +count: +(?P<count>[0-9]+),'
                        r' +rough +average +sources +per +group:'
                        r' +(?P<avg_count>[0-9.]+)$')
        # Group: ff32::/32, Source count: 0
        # Group: ff33:0:0:1197::1/128, Source count: 1
        p7 = re.compile(r'^\s*Group: +(?P<group_ip>\S+), +Source count:'
                        r' +(?P<src_count>[0-9]+)$')
        # 2001:180:1:57::1181  968          49478           51    0     0.000   bps  1
        # (*,G)           0            0               0     0         0.000   bps  2
        p8 = re.compile(r'^\s*(?P<source>\S+) +(?P<packets>[0-9]+)'
                        r' +(?P<bytes>[0-9]+) +(?P<aps>[0-9]+)'
                        r' +(?P<pps>[0-9]+) +(?P<bitrate>[0-9.]+)'
                        r' +(?P<bitrate_unit>[kmgt]?bps) +(?P<oifs>[0-9]+)$')

        for line in out.splitlines():
            line = line.strip()
            if not line:
                continue

            # IPv6 Multicast Routing Table for VRF "default"
            m = p1.match(line)
            if m:
                groups = m.groupdict()
                vrf = groups['vrf']
                vrf = vrf.replace('"', "")
                address_family = groups['address_family'].lower()
                address_family_dict = mroute_dict.setdefault('vrf', {}). \
                    setdefault(vrf, {}). \
                    setdefault('address_family', {}). \
                    setdefault(address_family, {})
                continue

            # Total number of (*,G) routes: 34
            m = p2.match(line)
            if m:
                count_multicast_starg = m.groupdict()['count']
                address_family_dict.setdefault(
                    'count_multicast_starg',
                    int(count_multicast_starg))
                continue

            # Total number of (S,G) routes: 17
            m = p3.match(line)
            if m:
                count_multicast_sg = m.groupdict()['count']
                address_family_dict.setdefault(
                    'count_multicast_sg',
                    int(count_multicast_sg))
                continue

            # Total number of routes: 51
            m = p4.match(line)
            if m:
                count_multicast_total = m.groupdict()['count']
                address_family_dict.setdefault(
                    'count_multicast_total',
                    int(count_multicast_total))
                continue

            # Total number of (*,G-prefix) routes: 0
            m = p5.match(line)
            if m:
                count_multicast_starg_prefix = m.groupdict()['count']
                address_family_dict.setdefault(
                    'count_multicast_starg_prefix',
                    int(count_multicast_starg_prefix))
                continue

            # Group count: 41, rough average sources per group: 3.0
            m = p6.match(line)
            if m:
                groups = m.groupdict()
                address_family_dict.setdefault(
                    'group_count',
                    int(groups['count']))
                address_family_dict.setdefault(
                    'avg_source_per_group',
                    float(groups['avg_count']))
                continue

            # Group: ff32::/32, Source count: 0
            m = p7.match(line)
            if m:
                groups = m.groupdict()
                group_ip = groups['group_ip']
                source_count = groups['src_count']
                group_dict = address_family_dict.setdefault('groups', {}). \
                    setdefault(group_ip, {})
                group_dict.update({'source_count': int(source_count)})
                continue

            # 2001:180:1:57::1181  968          49478           51    0     0.000   bps  1
            # (*,G)           0            0               0     0         0.000   bps  2
            m = p8.match(line)
            if m:
                # Capture the values
                groups = m.groupdict()
                bitrate_value = float(groups['bitrate'])
                bitrate_unit = groups['bitrate_unit']

                # Convert to bps
                conversion_factors = {
                    'bps': 1,
                    'kbps': 1000,
                    'mbps': 1000000,
                    'gbps': 1000000000,
                    'tbps': 1000000000000
                }

                bitrate_in_bps = bitrate_value * conversion_factors.get(
                    bitrate_unit, 1)

                src_dict = group_dict.setdefault('source', {}). \
                    setdefault(groups['source'], {})
                src_dict.update({
                    'packets': int(groups['packets']),
                    'bytes': int(groups['bytes']),
                    'aps': int(groups['aps']),
                    'pps': int(groups['pps']),
                    'bitrate': bitrate_in_bps,
                    'bitrate_unit': 'bps',
                    'oifs': int(groups['oifs'])})
                continue
        return mroute_dict

# ===============================================
# Parser for 'dchal module 1 "mroutepd l3 show"'
# ===============================================

# Define the schema
class MroutepdL3ShowSchema(MetaParser):
    schema = {
        'all_mcast_pd_routes': {
            int: {
                Optional('rv_message'): str,
                Optional('g_ip_addr'): str,
                Optional('g_len'): int,
                Optional('s_ip_addr'): str,
                Optional('s_len'): int,
                Optional('vrf_bd'): int,
                Optional('cscale_data'): {
                    Optional('g_index'): int,
                    Optional('g_l2ptr'): int,
                    Optional('g_mcinfo_fp'): int,
                    Optional('min_mtu'): int,
                    Optional('mtu_idx'): int,
                    Optional('met_ptr'): int,
                    Optional('rpf_if'): int,
                    Optional('rpf_fail_send_to_sup'): bool,
                    Optional('no_dc_sup_redirect'): bool,
                    Optional('drop'): bool,
                    Optional('slot'): int,
                    Optional('s_index'): int,
                    Optional('sg_index'): int,
                    Optional('sg_l2ptr'): int,
                    Optional('sg_mcinfo_fp'): int,
                    Optional('sg_fp'): int,
                    Optional('sg_hash_idx'): int,
                    Optional('sg_hit_idx'): int,
                    Optional('wildcard'): bool,
                    Optional('met_list'): {
                        Optional('bd_num'): int,
                        Optional('outer_bd'): int,
                        Optional('mc_idx'): int,
                        Optional('met_slice_list'): {
                            Optional('slice_list'): str
                        }
                    }
                }
            }
        }
    }

# Define the parser
class MroutepdL3Show(MroutepdL3ShowSchema):
    cli_command = 'dchal module 1 "mroutepd l3 show"'

    def cli(self, output=None):
        if output is None:
            output = self.device.execute(self.cli_command)

        # Initialize the parsed dictionary
        parsed_dict = {}
        route_index = 0

        # all_mcast_pd_routes {
        p1 = re.compile(r'^all_mcast_pd_routes \{$')
        
        # rv_message: "Success\n"
        p2 = re.compile(r'^rv_message: "(?P<rv_message>[^"]+)"$')
        
        # g_ip_addr: "232.0.0.0"
        p3 = re.compile(r'^g_ip_addr: "(?P<g_ip_addr>[^"]+)"$')
        
        # g_len: 8
        p4 = re.compile(r'^g_len: (?P<g_len>\d+)$')
        
        # s_ip_addr: "0.0.0.0"
        p5 = re.compile(r'^s_ip_addr: "(?P<s_ip_addr>[^"]+)"$')
        
        # s_len: 32
        p6 = re.compile(r'^s_len: (?P<s_len>\d+)$')
        
        # vrf_bd: 1
        p7 = re.compile(r'^vrf_bd: (?P<vrf_bd>\d+)$')
        
        # g_index: 262181
        p8 = re.compile(r'^g_index: (?P<g_index>\d+)$')
        
        # g_l2ptr: 6
        p9 = re.compile(r'^g_l2ptr: (?P<g_l2ptr>\d+)$')
        
        # g_mcinfo_fp: 30
        p10 = re.compile(r'^g_mcinfo_fp: (?P<g_mcinfo_fp>\d+)$')
        
        # min_mtu: 1500
        p11 = re.compile(r'^min_mtu: (?P<min_mtu>\d+)$')
        
        # mtu_idx: 1
        p12 = re.compile(r'^mtu_idx: (?P<mtu_idx>\d+)$')
        
        # met_ptr: 1
        p13 = re.compile(r'^met_ptr: (?P<met_ptr>\d+)$')
        
        # rpf_if: 4102
        p14 = re.compile(r'^rpf_if: (?P<rpf_if>\d+)$')
        
        # rpf_fail_send_to_sup: true
        p15 = re.compile(r'^rpf_fail_send_to_sup: (?P<rpf_fail_send_to_sup>true|false)$')
        
        # no_dc_sup_redirect: true
        p16 = re.compile(r'^no_dc_sup_redirect: (?P<no_dc_sup_redirect>true|false)$')
        
        # drop: true
        p17 = re.compile(r'^drop: (?P<drop>true|false)$')
        
        # slot: 1
        p18 = re.compile(r'^slot: (?P<slot>\d+)$')
        
        # s_index: 67113077
        p19 = re.compile(r'^s_index: (?P<s_index>\d+)$')
        
        # sg_index: 68945208
        p20 = re.compile(r'^sg_index: (?P<sg_index>\d+)$')
        
        # sg_l2ptr: 4
        p21 = re.compile(r'^sg_l2ptr: (?P<sg_l2ptr>\d+)$')
        
        # sg_mcinfo_fp: 30
        p22 = re.compile(r'^sg_mcinfo_fp: (?P<sg_mcinfo_fp>\d+)$')
        
        # sg_fp: 7
        p23 = re.compile(r'^sg_fp: (?P<sg_fp>\d+)$')
        
        # sg_hash_idx: 668
        p24 = re.compile(r'^sg_hash_idx: (?P<sg_hash_idx>\d+)$')
        
        # sg_hit_idx: 1336
        p25 = re.compile(r'^sg_hit_idx: (?P<sg_hit_idx>\d+)$')
        
        # wildcard: true
        p26 = re.compile(r'^wildcard: (?P<wildcard>true|false)$')
        
        # bd_num: 4105
        p27 = re.compile(r'^bd_num: (?P<bd_num>\d+)$')
        
        # outer_bd: 4105
        p28 = re.compile(r'^outer_bd: (?P<outer_bd>\d+)$')
        
        # mc_idx: 4102
        p29 = re.compile(r'^mc_idx: (?P<mc_idx>\d+)$')
        
        # slice_list: "3"
        p30 = re.compile(r'^slice_list: "(?P<slice_list>[^"]+)"$')

        # Parsing logic
        for line in output.splitlines():
            line = line.strip()

            # all_mcast_pd_routes {
            m = p1.match(line)
            if m:
                route_index += 1
                if 'all_mcast_pd_routes' not in parsed_dict:
                    parsed_dict['all_mcast_pd_routes'] = {}
                parsed_dict['all_mcast_pd_routes'][route_index] = {}
                continue

            # rv_message: "Success\n"
            m = p2.match(line)
            if m:
                parsed_dict['all_mcast_pd_routes'][route_index]['rv_message'] = m.group('rv_message')
                continue

            # g_ip_addr: "232.0.0.0"
            m = p3.match(line)
            if m:
                parsed_dict['all_mcast_pd_routes'][route_index]['g_ip_addr'] = m.group('g_ip_addr')
                continue

            # g_len: 8
            m = p4.match(line)
            if m:
                parsed_dict['all_mcast_pd_routes'][route_index]['g_len'] = int(m.group('g_len'))
                continue

            # s_ip_addr: "0.0.0.0"
            m = p5.match(line)
            if m:
                parsed_dict['all_mcast_pd_routes'][route_index]['s_ip_addr'] = m.group('s_ip_addr')
                continue

            # s_len: 32
            m = p6.match(line)
            if m:
                parsed_dict['all_mcast_pd_routes'][route_index]['s_len'] = int(m.group('s_len'))
                continue

            # vrf_bd: 1
            m = p7.match(line)
            if m:
                parsed_dict['all_mcast_pd_routes'][route_index]['vrf_bd'] = int(m.group('vrf_bd'))
                continue

            # g_index: 262181
            m = p8.match(line)
            if m:
                parsed_dict['all_mcast_pd_routes'][route_index].setdefault('cscale_data', {})['g_index'] = int(m.group('g_index'))
                continue

            # g_l2ptr: 6
            m = p9.match(line)
            if m:
                parsed_dict['all_mcast_pd_routes'][route_index].setdefault('cscale_data', {})['g_l2ptr'] = int(m.group('g_l2ptr'))
                continue

            # g_mcinfo_fp: 30
            m = p10.match(line)
            if m:
                parsed_dict['all_mcast_pd_routes'][route_index].setdefault('cscale_data', {})['g_mcinfo_fp'] = int(m.group('g_mcinfo_fp'))
                continue

            # min_mtu: 1500
            m = p11.match(line)
            if m:
                parsed_dict['all_mcast_pd_routes'][route_index].setdefault('cscale_data', {})['min_mtu'] = int(m.group('min_mtu'))
                continue

            # mtu_idx: 1
            m = p12.match(line)
            if m:
                parsed_dict['all_mcast_pd_routes'][route_index].setdefault('cscale_data', {})['mtu_idx'] = int(m.group('mtu_idx'))
                continue

            # met_ptr: 1
            m = p13.match(line)
            if m:
                parsed_dict['all_mcast_pd_routes'][route_index].setdefault('cscale_data', {})['met_ptr'] = int(m.group('met_ptr'))
                continue

            # rpf_if: 4102
            m = p14.match(line)
            if m:
                parsed_dict['all_mcast_pd_routes'][route_index].setdefault('cscale_data', {})['rpf_if'] = int(m.group('rpf_if'))
                continue

            # rpf_fail_send_to_sup: true
            m = p15.match(line)
            if m:
                parsed_dict['all_mcast_pd_routes'][route_index].setdefault('cscale_data', {})['rpf_fail_send_to_sup'] = m.group('rpf_fail_send_to_sup') == 'true'
                continue

            # no_dc_sup_redirect: true
            m = p16.match(line)
            if m:
                parsed_dict['all_mcast_pd_routes'][route_index].setdefault('cscale_data', {})['no_dc_sup_redirect'] = m.group('no_dc_sup_redirect') == 'true'
                continue

            # drop: true
            m = p17.match(line)
            if m:
                parsed_dict['all_mcast_pd_routes'][route_index].setdefault('cscale_data', {})['drop'] = m.group('drop') == 'true'
                continue

            # slot: 1
            m = p18.match(line)
            if m:
                parsed_dict['all_mcast_pd_routes'][route_index].setdefault('cscale_data', {})['slot'] = int(m.group('slot'))
                continue

            # s_index: 67113077
            m = p19.match(line)
            if m:
                parsed_dict['all_mcast_pd_routes'][route_index].setdefault('cscale_data', {})['s_index'] = int(m.group('s_index'))
                continue

            # sg_index: 68945208
            m = p20.match(line)
            if m:
                parsed_dict['all_mcast_pd_routes'][route_index].setdefault('cscale_data', {})['sg_index'] = int(m.group('sg_index'))
                continue

            # sg_l2ptr: 4
            m = p21.match(line)
            if m:
                parsed_dict['all_mcast_pd_routes'][route_index].setdefault('cscale_data', {})['sg_l2ptr'] = int(m.group('sg_l2ptr'))
                continue

            # sg_mcinfo_fp: 30
            m = p22.match(line)
            if m:
                parsed_dict['all_mcast_pd_routes'][route_index].setdefault('cscale_data', {})['sg_mcinfo_fp'] = int(m.group('sg_mcinfo_fp'))
                continue

            # sg_fp: 7
            m = p23.match(line)
            if m:
                parsed_dict['all_mcast_pd_routes'][route_index].setdefault('cscale_data', {})['sg_fp'] = int(m.group('sg_fp'))
                continue

            # sg_hash_idx: 668
            m = p24.match(line)
            if m:
                parsed_dict['all_mcast_pd_routes'][route_index].setdefault('cscale_data', {})['sg_hash_idx'] = int(m.group('sg_hash_idx'))
                continue

            # sg_hit_idx: 1336
            m = p25.match(line)
            if m:
                parsed_dict['all_mcast_pd_routes'][route_index].setdefault('cscale_data', {})['sg_hit_idx'] = int(m.group('sg_hit_idx'))
                continue

            # wildcard: true
            m = p26.match(line)
            if m:
                parsed_dict['all_mcast_pd_routes'][route_index].setdefault('cscale_data', {})['wildcard'] = m.group('wildcard') == 'true'
                continue

            # bd_num: 4105
            m = p27.match(line)
            if m:
                parsed_dict['all_mcast_pd_routes'][route_index].setdefault('cscale_data', {}).setdefault('met_list', {})['bd_num'] = int(m.group('bd_num'))
                continue

            # outer_bd: 4105
            m = p28.match(line)
            if m:
                parsed_dict['all_mcast_pd_routes'][route_index].setdefault('cscale_data', {}).setdefault('met_list', {})['outer_bd'] = int(m.group('outer_bd'))
                continue

            # mc_idx: 4102
            m = p29.match(line)
            if m:
                parsed_dict['all_mcast_pd_routes'][route_index].setdefault('cscale_data', {}).setdefault('met_list', {})['mc_idx'] = int(m.group('mc_idx'))
                continue

            # slice_list: "3"
            m = p30.match(line)
            if m:
                parsed_dict['all_mcast_pd_routes'][route_index].setdefault('cscale_data', {}).setdefault('met_list', {}).setdefault('met_slice_list', {})['slice_list'] = m.group('slice_list')
                continue

        return parsed_dict


class ShowIpMrouteSrSchema(MetaParser):
    """Schema for:
        show ip mroute sr {group}
        show ip mroute sr 229.0.0.1"""

    schema = {
        'vrf': {
            Any(): {
                'address_family': {
                    Any(): {
                        Optional('multicast_group'): {
                            Any(): {
                                Optional('source_address'): {
                                    Any(): {
                                        'uptime': str,
                                        'flags': str,
                                        'nat_mode': str,
                                        'nat_route_type': str,
                                        'incoming_interface_list': {
                                            Any(): {
                                                'rpf_nbr': str,
                                                Optional('internal'): bool,
                                                Optional('router_id'): str,
                                            },
                                        },
                                        Optional('oil_count_label'): str,
                                        Optional('oil_count'): int,
                                        'translation_list': {
                                            Optional('count_label'): str,
                                            'count': int,
                                            Optional('sr'): ListOf({
                                                'source_address': str,
                                                'multicast_group': str,
                                                'source_protocol': str,
                                                Optional('src_label'): str,
                                                'src_port': int,
                                                'destination_protocol': str,
                                                Optional('dst_label'): str,
                                                'dst_port': int,
                                                Optional('oif'): str,
                                            }),
                                        },
                                    },
                                },
                            },
                        },
                    },
                },
            },
        },
    }


class ShowIpMrouteSr(ShowIpMrouteSrSchema):
    """Parser for:
        show ip mroute sr {group}
        show ip mroute sr 229.0.0.1"""

    cli_command = 'show ip mroute sr {group}'

    exclude = [
        'flags',
        'incoming_interface_list',
        'oil_count',
        'translation_list',
        'uptime',
    ]

    def cli(self, command, output=None):
        if output is None:
            output = self.device.execute(command)

        ret_dict = {}
        route_dict = None
        vrf = None
        address_family = None

        # IP Multicast Routing Table for VRF "default"
        p1 = re.compile(
            r'^(?P<address_family>\S+) +[mM]ulticast +[rR]outing +'
            r'[tT]able +for +VRF +"(?P<vrf>[^"]+)"$'
        )

        # (172.16.1.10/32, 229.0.0.1/32), uptime: 00:38:00, pim ip
        p2 = re.compile(
            r'^\((?P<source_address>[0-9\.\*\/]+), +'
            r'(?P<multicast_group>[a-zA-Z0-9\.\:\/]+)\), +'
            r'uptime: +(?P<uptime>[0-9a-zA-Z\:\.]+), +'
            r'(?P<flags>[a-zA-Z0-9 ]+)$'
        )

        # NAT Mode: Egress
        p3 = re.compile(r'^NAT +Mode: +(?P<nat_mode>\S+)$')

        # NAT Route Type: Pre
        p4 = re.compile(r'^NAT +Route +Type: +(?P<nat_route_type>\S+)$')

        # Incoming interface: Ethernet1/1, RPF nbr: 172.16.1.10, internal
        p5 = re.compile(
            r'^Incoming +interface: +'
            r'(?P<incoming_interface>[a-zA-Z0-9\/\-\.]+), +'
            r'RPF +nbr: +(?P<rpf_nbr>[0-9\.]+)'
            r'(?:, +(?P<internal>internal))?'
            r'(?: +\(Router-Id: +(?P<router_id>[0-9\.]+)\))?$'
        )

        # Outgoing interface list: (count: 0)
        p6 = re.compile(
            r'^Outgoing +interface +list: +\((?P<oil_count_label>count:) +'
            r'(?P<oil_count>[0-9]+)\)$'
        )

        # Translation list: (count: 1)
        p7 = re.compile(
            r'^Translation +list: +\((?P<count_label>count:) +'
            r'(?P<translation_count>[0-9]+)\)$'
        )

        # SR: (172.16.1.10, 2.0.0.10) udp src: 3000 udp dst: 3000
        p8 = re.compile(
            r'^SR: +\((?P<sr_source_address>[0-9\.\*\/]+), +'
            r'(?P<sr_multicast_group>[a-zA-Z0-9\.\:\/]+)\) +'
            r'(?P<source_protocol>\S+) +(?P<src_label>src:) +'
            r'(?P<src_port>[0-9]+) +(?P<destination_protocol>\S+) +'
            r'(?P<dst_label>dst:) +'
            r'(?P<dst_port>[0-9]+)(?: +OIF: +'
            r'(?P<oif>[a-zA-Z0-9\/\-\.]+))?$'
        )

        for line in output.splitlines():
            line = line.strip()
            if not line:
                continue

            # IP Multicast Routing Table for VRF "default"
            m = p1.match(line)
            if m:
                group_dict = m.groupdict()
                vrf = group_dict['vrf']
                address_family = group_dict['address_family'].lower()
                if address_family == 'ip':
                    address_family = 'ipv4'
                route_dict = None
                continue

            # (172.16.1.10/32, 229.0.0.1/32), uptime: 00:38:00, pim ip
            m = p2.match(line)
            if m and vrf is not None and address_family is not None:
                group_dict = m.groupdict()
                source_address = group_dict['source_address']
                multicast_group = group_dict['multicast_group']
                route_dict = ret_dict.setdefault('vrf', {}) \
                    .setdefault(vrf, {}) \
                    .setdefault('address_family', {}) \
                    .setdefault(address_family, {}) \
                    .setdefault('multicast_group', {}) \
                    .setdefault(multicast_group, {}) \
                    .setdefault('source_address', {}) \
                    .setdefault(source_address, {})
                route_dict.update({
                    'uptime': group_dict['uptime'],
                    'flags': ' '.join(sorted(group_dict['flags'].split())),
                })
                continue

            # NAT Mode: Egress
            m = p3.match(line)
            if m and route_dict is not None:
                route_dict['nat_mode'] = m.groupdict()['nat_mode']
                continue

            # NAT Route Type: Pre
            m = p4.match(line)
            if m and route_dict is not None:
                route_dict['nat_route_type'] = m.groupdict()['nat_route_type']
                continue

            # Incoming interface: Ethernet1/1, RPF nbr: 172.16.1.10, internal
            m = p5.match(line)
            if m and route_dict is not None:
                group_dict = m.groupdict()
                incoming_interface = Common.convert_intf_name(
                    group_dict['incoming_interface']
                )
                incoming_dict = route_dict.setdefault(
                    'incoming_interface_list', {}
                ).setdefault(incoming_interface, {})
                incoming_dict['rpf_nbr'] = group_dict['rpf_nbr']
                if group_dict.get('internal'):
                    incoming_dict['internal'] = True
                if group_dict.get('router_id'):
                    incoming_dict['router_id'] = group_dict['router_id']
                continue

            # Outgoing interface list: (count: 0)
            m = p6.match(line)
            if m and route_dict is not None:
                group_dict = m.groupdict()
                route_dict['oil_count_label'] = (
                    group_dict['oil_count_label'].rstrip(':')
                )
                route_dict['oil_count'] = int(group_dict['oil_count'])
                continue

            # Translation list: (count: 1)
            m = p7.match(line)
            if m and route_dict is not None:
                group_dict = m.groupdict()
                translation_dict = route_dict.setdefault(
                    'translation_list', {}
                )
                translation_dict['count_label'] = (
                    group_dict['count_label'].rstrip(':')
                )
                translation_dict['count'] = int(
                    group_dict['translation_count']
                )
                continue

            # SR: (172.16.1.10, 2.0.0.10) udp src: 3000 udp dst: 3000
            m = p8.match(line)
            if m and route_dict is not None:
                group_dict = m.groupdict()
                sr_dict = {
                    'source_address': group_dict['sr_source_address'],
                    'multicast_group': group_dict['sr_multicast_group'],
                    'source_protocol': group_dict['source_protocol'],
                    'src_label': group_dict['src_label'].rstrip(':'),
                    'src_port': int(group_dict['src_port']),
                    'destination_protocol': group_dict['destination_protocol'],
                    'dst_label': group_dict['dst_label'].rstrip(':'),
                    'dst_port': int(group_dict['dst_port']),
                }
                if group_dict.get('oif'):
                    sr_dict['oif'] = Common.convert_intf_name(
                        group_dict['oif']
                    )

                route_dict.setdefault(
                    'translation_list', {}
                ).setdefault('sr', []).append(sr_dict)
                continue

        return ret_dict


class ShowIpMrouteSourceTreeVrfAllSchema(MetaParser):
    """Schema for:
        show ip mroute <group> <source> source-tree vrf all
        show ip mroute 225.1.1.7 47.1.1.2 source-tree vrf all"""

    schema = {
        'vrf': {
            Any(): {
                'address_family': {
                    Any(): {
                        Optional('multicast_group'): {
                            Any(): {
                                Optional('source_address'): {
                                    Any(): {
                                        Optional('uptime'): str,
                                        Optional('flags'): str,
                                        Optional('oil_count'): int,
                                        Optional('bidir'): bool,
                                        Optional('incoming_interface_list'): ListOf(
                                            {
                                                Optional('interface'): str,
                                                Optional('rpf_nbr'): str,
                                                Optional('internal'): bool,
                                                Optional('router_id'): str,
                                            }
                                        ),
                                        Optional('outgoing_interface_list'): ListOf(
                                            {
                                                Optional('interface'): str,
                                                Optional('oil_uptime'): str,
                                                Optional('oil_flags'): str,
                                                Optional('flag'): str,
                                            }
                                        ),
                                        Optional('extranet_receiver_list'): {
                                            Optional('vrf_count'): int,
                                            Optional('oif_count'): int,
                                            Optional('vrf'): {
                                                Any(): {
                                                    Optional('source_address'): str,
                                                    Optional('multicast_group'): str,
                                                    Optional('oif_count'): int,
                                                },
                                            },
                                        },
                                    },
                                },
                            },
                        },
                    },
                },
            },
        },
    }


class ShowIpMrouteSourceTreeVrfAll(ShowIpMrouteSourceTreeVrfAllSchema):
    """Parser for:
        show ip mroute <group> <source> source-tree vrf all
        show ip mroute 225.1.1.7 47.1.1.2 source-tree vrf all"""

    cli_command = 'show ip mroute {group} {source} source-tree vrf all'

    exclude = [
        'flags',
        'incoming_interface_list',
        'oil_count',
        'outgoing_interface_list',
        'oil_flags',
        'oil_uptime',
        'uptime',
    ]

    def cli(self, command, output=None, **kwargs):
        if output is None:
            output = self.device.execute(command)

        ret_dict = {}
        route_dict = None
        current_extranet_vrf = None
        vrf = None
        address_family = None

        # IP Multicast Routing Table for VRF "default"
        # IP Multicast Routing Table for VRF "blue"
        p1 = re.compile(
            r'^(?P<address_family>\S+) +[mM]ulticast +[rR]outing +'
            r'[tT]able +for +VRF +"(?P<vrf>[^"]+)"$'
        )

        # (47.1.1.2/32, 225.1.1.7/32), uptime: 00:09:12, pim mrib ip
        # (47.1.1.2/32, 225.1.1.7/32), uptime: 00:09:14, ip pim mrib
        p2 = re.compile(
            r'^\((?P<source_address>[0-9\.\*\/]+), +'
            r'(?P<multicast_group>[a-zA-Z0-9\.\/\:]+)\), *'
            r'(?:(?P<bidir>bidir), +)?uptime: +'
            r'(?P<uptime>[0-9a-zA-Z\:\.]+),?'
            r'(?: *(?P<flags>[0-9a-zA-Z\(\)\s]+))?$'
        )

        # Incoming interface: Ethernet1/49, RPF nbr: 40.1.1.2
        # Incoming interface: Ethernet1/9, RPF nbr: 10.234.1.2, internal (Router-Id: 2.2.2.2)
        p3 = re.compile(
            r'^Incoming +interface: +'
            r'(?P<incoming_interface>[a-zA-Z0-9\/\-\.]+), +'
            r'RPF +nbr: +(?P<rpf_nbr>[0-9\.]+)'
            r'(?:, *(?P<internal>internal))?'
            r'(?: +\(Router-Id: +(?P<router_id>[0-9\.]+)\))?$'
        )

        # Outgoing interface list: (count: 1)
        # Outgoing interface list: (count: 0)
        p4 = re.compile(
            r'^Outgoing +interface +list: +\(count: +'
            r'(?P<oil_count>[0-9]+)\)$'
        )

        # Vlan10, uptime: 00:09:12, mrib
        # Vlan200, uptime: 03:01:01, mrib, (bridge-only)
        p5 = re.compile(
            r'^(?P<outgoing_interface>[a-zA-Z0-9\/\.\-]+), +'
            r'uptime: +(?P<oil_uptime>[a-zA-Z0-9\:]+), +'
            r'(?P<oil_flags>[a-zA-Z0-9\,\.\(\)\s]+?)'
            r'(?:, +\((?P<flag>[\S\s]+)\))?$'
        )

        # Extranet receiver list: (vrf count: 2, OIF count: 2)
        p6 = re.compile(
            r'^Extranet +receiver +list: +\(vrf +count: +'
            r'(?P<vrf_count>[0-9]+), +OIF +count: +'
            r'(?P<oif_count>[0-9]+)\)$'
        )

        # (47.1.1.2/32, 225.1.1.7/32) OIF count: 1
        # (*, 225.1.1.1/32) OIF count: 1
        p7 = re.compile(
            r'^\((?P<source_address>[0-9\.\*\/]+), +'
            r'(?P<multicast_group>[a-zA-Z0-9\.\/\:]+)\) +'
            r'OIF +count: +(?P<oif_count>[0-9]+)$'
        )

        # Group not found
        p8 = re.compile(r'^Group +not +found$')

        for line in output.splitlines():
            line = line.strip()
            if not line:
                continue

            # Group not found
            m = p8.match(line)
            if m:
                route_dict = None
                current_extranet_vrf = None
                continue

            # IP Multicast Routing Table for VRF "default"
            m = p1.match(line)
            if m:
                group_dict = m.groupdict()
                vrf = group_dict['vrf']
                address_family = group_dict['address_family'].lower() + 'v4'
                route_dict = None
                current_extranet_vrf = None
                continue

            # (47.1.1.2/32, 225.1.1.7/32), uptime: 00:09:12, pim mrib ip
            m = p2.match(line)
            if m and vrf is not None and address_family is not None:
                group_dict = m.groupdict()
                source_address = group_dict['source_address']
                multicast_group = group_dict['multicast_group']
                flags = group_dict.get('flags')

                route_dict = ret_dict.setdefault('vrf', {}).setdefault(vrf, {}) \
                    .setdefault('address_family', {}) \
                    .setdefault(address_family, {}) \
                    .setdefault('multicast_group', {}) \
                    .setdefault(multicast_group, {}) \
                    .setdefault('source_address', {}) \
                    .setdefault(source_address, {})

                route_dict['uptime'] = group_dict['uptime']
                if flags:
                    route_dict['flags'] = ' '.join(sorted(flags.split()))
                if group_dict.get('bidir'):
                    route_dict['bidir'] = True

                current_extranet_vrf = None
                continue

            # Incoming interface: Ethernet1/49, RPF nbr: 40.1.1.2
            m = p3.match(line)
            if m and route_dict is not None:
                group_dict = m.groupdict()
                incoming_interface = Common.convert_intf_name(
                    group_dict['incoming_interface']
                )
                incoming_dict = {
                    'interface': incoming_interface,
                    'rpf_nbr': group_dict['rpf_nbr'],
                }
                if group_dict.get('internal'):
                    incoming_dict['internal'] = True
                if group_dict.get('router_id'):
                    incoming_dict['router_id'] = group_dict['router_id']
                route_dict.setdefault('incoming_interface_list', []).append(
                    incoming_dict
                )
                continue

            # Outgoing interface list: (count: 1)
            m = p4.match(line)
            if m and route_dict is not None:
                route_dict['oil_count'] = int(m.groupdict()['oil_count'])
                continue

            # Vlan10, uptime: 00:09:12, mrib
            m = p5.match(line)
            if m and route_dict is not None:
                group_dict = m.groupdict()
                outgoing_dict = {
                    'interface': Common.convert_intf_name(
                        group_dict['outgoing_interface']
                    ),
                    'oil_uptime': group_dict['oil_uptime'],
                    'oil_flags': ' '.join(
                        sorted(group_dict['oil_flags'].split())
                    ),
                }
                if group_dict.get('flag'):
                    outgoing_dict['flag'] = group_dict['flag']
                route_dict.setdefault('outgoing_interface_list', []).append(
                    outgoing_dict
                )
                continue

            # Extranet receiver list: (vrf count: 2, OIF count: 2)
            m = p6.match(line)
            if m and route_dict is not None:
                group_dict = m.groupdict()
                extranet_dict = route_dict.setdefault(
                    'extranet_receiver_list', {}
                )
                extranet_dict['vrf_count'] = int(group_dict['vrf_count'])
                extranet_dict['oif_count'] = int(group_dict['oif_count'])
                current_extranet_vrf = None
                continue

            # Extranet receiver in vrf red:
            if (line.startswith('Extranet receiver in vrf ')
                    and line.endswith(':') and route_dict is not None):
                current_extranet_vrf = line.split(' vrf ', 1)[1][:-1]
                route_dict.setdefault('extranet_receiver_list', {}) \
                    .setdefault('vrf', {}) \
                    .setdefault(current_extranet_vrf, {})
                continue

            # (47.1.1.2/32, 225.1.1.7/32) OIF count: 1
            m = p7.match(line)
            if (m and route_dict is not None
                    and current_extranet_vrf is not None):
                group_dict = m.groupdict()
                extranet_vrf_dict = route_dict.setdefault(
                    'extranet_receiver_list', {}
                ).setdefault('vrf', {}).setdefault(current_extranet_vrf, {})
                extranet_vrf_dict.update({
                    'source_address': group_dict['source_address'],
                    'multicast_group': group_dict['multicast_group'],
                    'oif_count': int(group_dict['oif_count']),
                })
                continue

        return ret_dict


class ShowIpMrouteSharedTreeVrfAll(ShowIpMrouteVrfAll):
    """Parser for show ip mroute shared-tree vrf all"""

    cli_command = 'show ip mroute shared-tree vrf all'

    def cli(self, command=None, output=None, **kwargs):
        if output is None:
            output = self.device.execute(command or self.cli_command)

        return super().cli(output=output)
