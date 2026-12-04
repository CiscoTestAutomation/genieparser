"""show_lisp_l2_multihoming.py

IOSXE parsers for the following show commands:
    * show lisp multihoming site-id *
    * show lisp multihoming site-id * detail
    * show lisp multihoming site-id {site_id}
    * show lisp multihoming site-id {site_id} detail
    * show lisp multihoming site-id {site_id} statistics
    * show lisp multihoming site-id {site_id} instance-id {instance_id}
    * show lisp multihoming site-id {site_id} instance-id *
    * show lisp multihoming site-id * database
    * show lisp multihoming site-id {site_id} database
    * show lisp multihoming site-id {site_id} instance-id {instance_id} database
    * show lisp multihoming site-id {site_id} instance-id * database
    * show lisp multihoming site-id {site_id} database {prefix}
    * show lisp multihoming site-id * server
    * show lisp multihoming site-id {site_id} server
    * show lisp multihoming site-id {site_id} instance-id {instance_id} server
    * show lisp multihoming site-id {site_id} instance-id * server
    * show lisp multihoming site-id {site_id} instance-id {instance_id} server detail
    * show lisp multihoming site-id * server detail
    * show lisp multihoming site-id {site_id} server detail
    * show lisp multihoming site-id {site_id} server {prefix}
"""

# Python
import re

# Metaparser
from genie.metaparser import MetaParser
from genie.metaparser.util.exceptions import SchemaEmptyParserError
from genie.metaparser.util.schemaengine import Any, ListOf, Optional, Or

from genie.libs.parser.iosxe.show_lisp_super import (
    ShowLispSiteDetailSuperParser,
    ShowLispSiteSuperParser,
)


class ShowLispMultihomingSiteIdSchema(MetaParser):
    """Schema for:
        * show lisp multihoming site-id *
        * show lisp multihoming site-id * detail
        * show lisp multihoming site-id {site_id}
        * show lisp multihoming site-id {site_id} detail
    """

    schema = {
        'lisp_id': {
            int: {
                'multihoming_site_id': {
                    int: {
                        Optional('type'): str,
                        Optional('mode'): str,
                        Optional('peer_sync'): str,
                        Optional('stp_tracking'): str,
                        Optional('interfaces'): ListOf(str),
                        Optional('interface_status'): str,
                        Optional('l2_host_count'): int,
                        Optional('multihoming_peers'): {
                            str: {
                                'priority': int,
                                'weight': int,
                                'source': str,
                                'state': str,
                            }
                        },
                        Optional('df_status'): {
                            Optional('active'): str,
                            Optional('standby'): str,
                        },
                    }
                }
            }
        }
    }


class ShowLispMultihomingSiteId(ShowLispMultihomingSiteIdSchema):
    """Parser for:
        * show lisp multihoming site-id *
        * show lisp multihoming site-id {site_id}
    """

    cli_command = [
        'show lisp multihoming site-id {site_id}',
        'show lisp multihoming site-id *',
    ]

    def cli(self, site_id=None, msi=None, output=None):
        site_id = site_id or msi
        if output is None:
            if site_id:
                output = self.device.execute(self.cli_command[0].format(site_id=site_id))
            else:
                output = self.device.execute(self.cli_command[1])

        if not output.strip():
            raise SchemaEmptyParserError("Parser Output is empty")

        ret_dict = {}
        lisp_id_dict = {}
        site_dict = {}

        # LISP L2 Multihoming Information for LISP top ID 0
        p1 = re.compile(
            r'^LISP\s+L2\s+Multihoming\s+Information\s+for\s+LISP\s+top\s+ID\s+'
            r'(?P<lisp_id>\d+)$'
        )

        # Multihoming Site ID: 123
        p2 = re.compile(r'^Multihoming\s+Site\s+ID:\s+(?P<msi>\d+)$')

        # Type:                Single-Active
        # Mode:                Single-Active
        # Peer Sync:           Enabled
        # STP Tracking:        Enabled
        # Interface(s):        Ethernet Gi1/0/1
        # Interface Status:    Down
        # L2 Host Count:       10
        # Active: 4100
        # Standby: 4101
        p3 = re.compile(
            r'^(?P<key>Type|Mode|Peer\s+Sync|STP\s+Tracking|Interface\(s\)|'
            r'Interface\s+Status|L2\s+Host\s+Count|Active|Standby):\s+'
            r'(?P<value>.+)$'
        )

        # 100.11.11.11   10/50   cfg-intf   site-self, reachable
        p4 = re.compile(
            r'^(?P<locator>(\d{1,3}\.){3}\d{1,3}|[a-fA-F\d\:]+)\s+'
            r'(?P<priority>\d+)\/(?P<weight>\d+)\s+'
            r'(?P<source>\S+)\s+'
            r'(?P<state>site-self,\s+reachable|site-other,\s+report-reachable|reachable)$'
        )

        key_map = {
            'Type': 'type',
            'Mode': 'mode',
            'Peer Sync': 'peer_sync',
            'STP Tracking': 'stp_tracking',
            'Interface Status': 'interface_status',
            'L2 Host Count': 'l2_host_count',
        }

        for line in output.splitlines():
            line = line.strip()
            if not line:
                continue

            # LISP L2 Multihoming Information for LISP top ID 0
            m = p1.match(line)
            if m:
                lisp_id = int(m.groupdict()['lisp_id'])
                lisp_id_dict = ret_dict.setdefault('lisp_id', {}).setdefault(lisp_id, {})
                continue

            # Multihoming Site ID: 123
            m = p2.match(line)
            if m:
                msi = int(m.groupdict()['msi'])
                site_dict = lisp_id_dict.setdefault('multihoming_site_id', {}).setdefault(msi, {})
                continue

            # 100.11.11.11   10/50   cfg-intf   site-self, reachable
            m = p4.match(line)
            if m:
                groups = m.groupdict()
                locator = groups['locator']
                peer_dict = site_dict.setdefault('multihoming_peers', {}).setdefault(locator, {})
                peer_dict.update({
                    'priority': int(groups['priority']),
                    'weight': int(groups['weight']),
                    'source': groups['source'],
                    'state': groups['state'],
                })
                continue

            # Type:                Single-Active
            # Mode:                Single-Active
            # Peer Sync:           Enabled
            # STP Tracking:        Enabled
            # Interface(s):        Ethernet Gi1/0/1
            # Interface Status:    Down
            # L2 Host Count:       10
            # Active: 4100
            # Standby: 4101
            m = p3.match(line)
            if m:
                groups = m.groupdict()
                key = groups['key']
                value = groups['value']

                if key == 'Interface(s)':
                    interfaces = [interface.strip() for interface in value.split(',') if interface.strip()]
                    site_dict.update({'interfaces': interfaces})
                elif key in ('Active', 'Standby'):
                    df_dict = site_dict.setdefault('df_status', {})
                    df_dict.update({key.lower(): value})
                elif key == 'L2 Host Count':
                    site_dict.update({key_map[key]: int(value)})
                elif key in key_map:
                    site_dict.update({key_map[key]: value})

        return ret_dict


class ShowLispMultihomingSiteIdDetail(ShowLispMultihomingSiteId):
    """Parser for:
        * show lisp multihoming site-id * detail
        * show lisp multihoming site-id {site_id} detail
    """

    cli_command = [
        'show lisp multihoming site-id {site_id} detail',
        'show lisp multihoming site-id * detail',
    ]


class ShowLispMultihomingSiteIdInstanceSchema(MetaParser):
    """Updated schema for site-id instance outputs"""

    schema = {
        'lisp_id': {
            int: {
                'multihoming_site_id': {
                    int: {
                        'instance_id': {
                            int: {
                                Optional('vlan'): int,
                                Optional('mst_instance'): Or(int, str),
                                Optional('type'): str,
                                Optional('mode'): str,
                                Optional('peer_sync'): str,
                                Optional('df_status'): str,
                                Optional('stp_tracking'): str,
                                Optional('root_id'): str,
                                Optional('root_port_site'): str,
                                Optional('root_path_cost'): Or(int, str),
                                Optional('interfaces'): ListOf(str),
                                Optional('interface_status'): str,
                                Optional('l2_host_count'): int,
                                Optional('l3_host_count'): int,
                                Optional('multihoming_peers'): {
                                    str: {
                                        'priority': int,
                                        'weight': int,
                                        'reachability': str,
                                        'root_id': str,
                                        'root_site': str,
                                        'root_cost': Or(int, str),
                                    }
                                },
                            }
                        }
                    }
                }
            }
        }
    }


class ShowLispMultihomingDatabaseSchema(MetaParser):
    """Updated schema for multihoming database views"""

    schema = {
        'multihoming_site_id': {
            int: {
                Optional('eid_prefix'): {
                    str: {
                        'locator_set': str,
                        'rloc_discovery': str,
                        'uptime': str,
                        'last_change': str,
                        'domain_id': str,
                        'service_insertion': str,
                        'locators': {
                            str: {
                                'priority': int,
                                'weight': int,
                                'source': str,
                                'state': str,
                            }
                        },
                        Optional('map_servers'): {
                            str: {
                                'uptime': str,
                                'ack': str,
                                'domain_id': str,
                            }
                        },
                    }
                },
                Optional('instance_id'): {
                    int: {
                        'eid_prefix': {
                            str: {
                                'locator_set': str,
                                'rloc_discovery': str,
                                'uptime': str,
                                'last_change': str,
                                'domain_id': str,
                                'service_insertion': str,
                                'locators': {
                                    str: {
                                        'priority': int,
                                        'weight': int,
                                        'source': str,
                                        'state': str,
                                    }
                                },
                            }
                        }
                    }
                },
            }
        }
    }


class ShowLispMultihomingStatisticsSchema(MetaParser):
    """Updated schema for multihoming statistics output"""

    schema = {
        'multihoming_site_id': {
            int: {
                'last_cleared': str,
                'mode': str,
                'peer_sync': str,
                'stp_tracking': str,
                'current_peers': int,
                'current_iids': int,
                'control_packets': {
                    str: {
                        Any(): Or(int, {str: int})
                    }
                },
                'eid': {
                    str: {
                        Any(): Or(int, {str: int})
                    }
                },
                'multihoming_events': {
                    Any(): Or(int, {str: int})
                },
                'errors': {
                    str: {
                        str: int
                    }
                },
            }
        }
    }


class ShowLispMultihomingSiteIdInstanceParserBase(object):
    """Updated parser logic for site-id instance-id commands"""

    def _parse_output(self, output, default_instance_id=None):
        if not output.strip():
            return {}

        ret_dict = {}
        lisp_id_dict = {}
        site_dict = {}
        instance_dict = None
        peers_dict = None
        in_peer_table = False

        # LISP L2 Multihoming Information for LISP top ID 0
        p1 = re.compile(r'^LISP\s+L2\s+Multihoming\s+Information\s+for\s+LISP\s+top\s+ID\s+(?P<lisp_id>\d+)$')

        # Multihoming Site ID: 600
        p2 = re.compile(r'^Multihoming\s+Site\s+ID:\s+(?P<site_id>\d+)$')

        # Instance-ID:         1101
        p3 = re.compile(r'^Instance-ID:\s+(?P<instance_id>\d+)$')

        # VLAN:              101
        # MST Instance:      -
        # DF Status:         Standby
        p4 = re.compile(
            r'^(?P<key>VLAN|MST\s+Instance|Type|Mode|Peer\s+Sync|DF\s+Status|STP\s+Tracking|Root\s+ID|Root\s+Port\s+Site|Root\s+Path\s+Cost|Interface\(s\)|Interface\s+Status|L2\s+Host\s+Count|L3\s+Host\s+Count):\s+(?P<value>.+)$'
        )

        # 100.11.11.11  10 / 50  site-self  32869.AABB.CC00.6F00  none  0
        p5 = re.compile(
            r'^(?P<locator>(\d{1,3}\.){3}\d{1,3}|[a-fA-F\d\:]+)\s+'
            r'(?P<priority>\d+)\s*/\s*(?P<weight>\d+)\s+'
            r'(?P<reachability>.+?)\s+'
            r'(?P<root_id>\S+)\s+'
            r'(?P<root_site>\S+)\s+'
            r'(?P<root_cost>\d+|-)$'
        )

        for raw_line in output.splitlines():
            line = raw_line.strip()
            if not line or line.startswith('iol'):
                continue

            # LISP L2 Multihoming Information for LISP top ID 0
            m = p1.match(line)
            if m:
                lisp_id = int(m.group('lisp_id'))
                lisp_id_dict = ret_dict.setdefault('lisp_id', {}).setdefault(lisp_id, {})
                continue

            # Multihoming Site ID: 600
            m = p2.match(line)
            if m:
                site_id = int(m.group('site_id'))
                site_dict = lisp_id_dict.setdefault('multihoming_site_id', {}).setdefault(site_id, {})
                instance_dict = None
                if default_instance_id is not None:
                    instance_dict = site_dict.setdefault('instance_id', {}).setdefault(int(default_instance_id), {})
                in_peer_table = False
                continue

            # Instance-ID:         1101
            m = p3.match(line)
            if m:
                instance_id = int(m.group('instance_id'))
                instance_dict = site_dict.setdefault('instance_id', {}).setdefault(instance_id, {})
                in_peer_table = False
                continue

            # Multihoming Peers:
            if line == 'Multihoming Peers:':
                peers_dict = instance_dict.setdefault('multihoming_peers', {}) if instance_dict is not None else None
                in_peer_table = True
                continue

            # Locator           Pri/Wgt      Reachability        Root-ID               Root-Site   Root-Cost
            if in_peer_table and line.startswith('Locator'):
                continue

            # 100.11.11.11  10 / 50  site-self  32869.AABB.CC00.6F00  none  0
            m = p5.match(line)
            if m and instance_dict is not None and in_peer_table:
                groups = m.groupdict()
                peers_dict[groups['locator']] = {
                    'priority': int(groups['priority']),
                    'weight': int(groups['weight']),
                    'reachability': groups['reachability'].strip(),
                    'root_id': groups['root_id'],
                    'root_site': groups['root_site'],
                    'root_cost': int(groups['root_cost']) if groups['root_cost'].isdigit() else groups['root_cost'],
                }
                continue

            # VLAN:              101
            # MST Instance:      -
            # DF Status:         Standby
            m = p4.match(line)
            if m and instance_dict is not None:
                groups = m.groupdict()
                key = groups['key']
                value = groups['value']
                normalized_key = key.lower().replace('-', '_').replace(' ', '_')
                in_peer_table = False

                if key == 'Interface(s)':
                    instance_dict['interfaces'] = [v.strip() for v in value.split(',') if v.strip()]
                elif key in ('VLAN', 'L2 Host Count', 'L3 Host Count'):
                    instance_dict[normalized_key] = int(value)
                elif key == 'Root Path Cost':
                    instance_dict[normalized_key] = int(value) if value.isdigit() else value
                elif key == 'MST Instance':
                    instance_dict[normalized_key] = int(value) if value.isdigit() else value
                else:
                    instance_dict[normalized_key] = value

        return ret_dict


class ShowLispMultihomingDatabaseSuperParser(ShowLispMultihomingDatabaseSchema):
    """Super parser for LISP multihoming site database commands."""

    def cli(self, output=None, default_instance_id=None):
        ret_dict = {}
        eid_prefix = None
        current_entry = None
        site_id = None
        section = None
        configured_instance_id = (
            int(default_instance_id)
            if default_instance_id not in (None, '*')
            else None
        )
        instance_id = configured_instance_id

        # L2-xTRs-00258, locator-set l2mh-loc-set-600, auto-discover-rlocs
        p1 = re.compile(r'^(?P<eid_prefix>\S+), locator-set (?P<locator_set>\S+), (?P<rloc_discovery>.+)$')

        # Uptime: 01:44:06, Last-change: 01:39:00
        p2 = re.compile(r'^Uptime:\s+(?P<uptime>[^,]+),\s+Last-change:\s+(?P<last_change>.+)$')

        # Domain-ID: local
        p3 = re.compile(r'^Domain-ID:\s+(?P<domain_id>.+)$')

        # L2 Multihoming Site ID: 600
        p4 = re.compile(r'^L2\s+Multihoming\s+Site\s+ID:\s+(?P<site_id>\d+)$')

        # Instance-ID: 1101
        p5 = re.compile(r'^Instance-ID:\s+(?P<instance_id>\d+)$')

        # Service-Insertion: N/A
        p6 = re.compile(r'^Service-Insertion:\s+(?P<service_insertion>.+)$')

        # Locator       Pri/Wgt  Source     State
        p7 = re.compile(r'^Locator\s+Pri/Wgt\s+Source\s+State$')

        # Map-server          Uptime         ACK  Domain-ID
        p8 = re.compile(r'^Map-server\s+Uptime\s+ACK\s+Domain-ID$')

        # 100.11.11.11   10/50   cfg-intf   site-self, reachable
        # 2001:db8:100:11::11       10/10   cfg-intf   site-self, reachable
        p9 = re.compile(
            r'^(?P<locator>(?:\d{1,3}\.){3}\d{1,3}|[a-fA-F\d:]+)\s+'
            r'(?P<priority>\d+)\/(?P<weight>\d+)\s+'
            r'(?P<source>\S+)\s+'
            r'(?P<state>.+)$'
        )

        # 2001:100:88:88::88  07:02:42       Yes  0
        p10 = re.compile(
            r'^(?P<map_server>(?:\d{1,3}\.){3}\d{1,3}|[a-fA-F\d:]+)\s+'
            r'(?P<uptime>\S+)\s+(?P<ack>Yes|No)\s+(?P<domain_id>\S+)$'
        )

        for line in output.splitlines():
            line = line.strip()
            if not line:
                continue

            # L2-xTRs-00258, locator-set l2mh-loc-set-600, auto-discover-rlocs
            m = p1.match(line)
            if m:
                groups = m.groupdict()
                eid_prefix = groups['eid_prefix']
                site_id = None
                instance_id = configured_instance_id
                section = None
                current_entry = {
                    'locator_set': groups['locator_set'],
                    'rloc_discovery': groups['rloc_discovery'],
                }
                continue

            # Uptime: 01:44:06, Last-change: 01:39:00
            m = p2.match(line)
            if m and current_entry is not None:
                groups = m.groupdict()
                current_entry['uptime'] = groups['uptime']
                current_entry['last_change'] = groups['last_change']
                continue

            # Domain-ID: local
            m = p3.match(line)
            if m and current_entry is not None:
                current_entry['domain_id'] = m.groupdict()['domain_id']
                continue

            # L2 Multihoming Site ID: 600
            m = p4.match(line)
            if m:
                site_id = int(m.groupdict()['site_id'])
                continue

            # Instance-ID: 1101
            m = p5.match(line)
            if m:
                instance_id = int(m.groupdict()['instance_id'])
                continue

            # Service-Insertion: N/A
            m = p6.match(line)
            if (m and current_entry is not None and
                    eid_prefix is not None and site_id is not None):
                current_entry['service_insertion'] = (
                    m.groupdict()['service_insertion'])
                site_dict = ret_dict.setdefault(
                    'multihoming_site_id', {}).setdefault(site_id, {})
                if instance_id is None:
                    parent_dict = site_dict.setdefault('eid_prefix', {})
                else:
                    parent_dict = site_dict.setdefault(
                        'instance_id', {}).setdefault(
                            instance_id, {}).setdefault('eid_prefix', {})
                entry_dict = parent_dict.setdefault(eid_prefix, {})
                entry_dict.update(current_entry)
                current_entry = entry_dict
                continue

            # Locator       Pri/Wgt  Source     State
            m = p7.match(line)
            if m:
                section = 'locators'
                continue

            # Map-server          Uptime         ACK  Domain-ID
            m = p8.match(line)
            if m:
                section = 'map_servers'
                continue

            # 100.11.11.11   10/50   cfg-intf   site-self, reachable
            # 2001:db8:100:11::11       10/10   cfg-intf   site-self, reachable
            m = p9.match(line)
            if (m and current_entry is not None and
                    section == 'locators'):
                groups = m.groupdict()
                current_entry.setdefault('locators', {})[groups['locator']] = {
                    'priority': int(groups['priority']),
                    'weight': int(groups['weight']),
                    'source': groups['source'],
                    'state': groups['state'],
                }
                continue

            # 2001:100:88:88::88  07:02:42       Yes  0
            m = p10.match(line)
            if (m and current_entry is not None and
                    section == 'map_servers'):
                groups = m.groupdict()
                current_entry.setdefault(
                    'map_servers', {})[groups['map_server']] = {
                        'uptime': groups['uptime'],
                        'ack': groups['ack'],
                        'domain_id': groups['domain_id'],
                    }

        return ret_dict


class ShowLispMultihomingSiteIdValueStatistics(ShowLispMultihomingStatisticsSchema):
    """Parser for show lisp multihoming site-id {site_id} statistics"""

    cli_command = 'show lisp multihoming site-id {site_id} statistics'

    def cli(self, site_id=None, msi=None, output=None):
        site_id = site_id or msi
        if output is None:
            output = self.device.execute(self.cli_command.format(site_id=site_id))

        if not output.strip():
            return {}

        ret_dict = {}
        current_section = None
        current_subsection = None

        # LISP Multihoming Statistics for MSI 600 - last cleared: 01:29:24
        p1 = re.compile(r'^LISP\s+Multihoming\s+Statistics\s+for\s+MSI\s+(?P<site_id>\d+)\s+-\s+last\s+cleared:\s+(?P<last_cleared>.+)$')

        # Control Packets:
        p2 = re.compile(r'^(?P<section>Control Packets|EID|Multihoming Events|Errors):$')

        # xTR:
        p3 = re.compile(r'^(?P<subsection>xTR|Map-Server):$')

        # Mode:                                     Single-Active
        p4 = re.compile(r'^(?P<label>.+?):\s*(?P<value>[^/]+)$')

        # Subscription entries created/deleted:                     0/0
        p5 = re.compile(r'^Subscription entries created/deleted:\s+(?P<created>\d+)/(?P<deleted>\d+)$')

        # Local MAC EIDs current/created/deleted:                   0/4/4
        p6 = re.compile(r'^Local MAC EIDs current/created/deleted:\s+(?P<current>\d+)/(?P<created>\d+)/(?P<deleted>\d+)$')

        # EID registrations with MSI sent/withdrawn:                34/0
        p7 = re.compile(r'^EID registrations with MSI sent/withdrawn:\s+(?P<sent>\d+)/(?P<withdrawn>\d+)$')

        # MSI mirror entries current/created/deleted:               2/11/9
        p8 = re.compile(r'^MSI mirror entries current/created/deleted:\s+(?P<current>\d+)/(?P<created>\d+)/(?P<deleted>\d+)$')

        # Publications applied/dropped:                             33/1
        p9 = re.compile(r'^Publications applied/dropped:\s+(?P<applied>\d+)/(?P<dropped>\d+)$')

        # MSI-tagged EID registrations received/withdrawn:          0/0
        p10 = re.compile(r'^MSI-tagged EID registrations received/withdrawn:\s+(?P<received>\d+)/(?P<withdrawn>\d+)$')

        # DF transitions to active/to standby:      6/7
        p11 = re.compile(r'^DF transitions to active/to standby:\s*(?P<active>\d+)/(?P<standby>\d+)$')

        # Failovers due to access/peer:             0/10
        p12 = re.compile(r'^Failovers due to access/peer:\s*(?P<access>\d+)/(?P<peer>\d+)$')

        # Access ports enabled/disabled by DF logic:6/17
        p13 = re.compile(r'^Access ports enabled/disabled by DF logic:\s*(?P<enabled>\d+)/(?P<disabled>\d+)$')

        # MSI mirror replay walks started/completed:6/6
        p14 = re.compile(r'^MSI mirror replay walks started/completed:\s*(?P<started>\d+)/(?P<completed>\d+)$')

        # Current active/standby IIDs:              2/2
        p15 = re.compile(r'^Current active/standby IIDs:\s*(?P<active>\d+)/(?P<standby>\d+)$')

        for raw_line in output.splitlines():
            line = raw_line.strip()
            if not line or line.startswith('iol'):
                continue

            # LISP Multihoming Statistics for MSI 600 - last cleared: 01:29:24
            m = p1.match(line)
            if m:
                site_key = int(m.group('site_id'))
                site_dict = ret_dict.setdefault('multihoming_site_id', {}).setdefault(site_key, {})
                site_dict['last_cleared'] = m.group('last_cleared')
                continue

            # Control Packets:
            m = p2.match(line)
            if m:
                current_section = m.group('section').lower().replace('-', '_').replace(' ', '_')
                current_subsection = None
                site_dict.setdefault(current_section, {})
                continue

            # xTR:
            m = p3.match(line)
            if m and current_section in ('control_packets', 'eid', 'errors'):
                current_subsection = m.group('subsection').lower().replace('-', '_').replace(' ', '_')
                site_dict[current_section].setdefault(current_subsection, {})
                continue

            if current_section in ('control_packets', 'eid', 'errors') and current_subsection:
                target = site_dict[current_section][current_subsection]
            elif current_section == 'multihoming_events':
                target = site_dict[current_section]
            else:
                target = None

            # Mode:                                     Single-Active
            m = p4.match(line)
            if m:
                label = m.group('label')
                value = m.group('value')
                key = label.lower().replace('-', '_').replace(' ', '_')
                value = int(value) if value.isdigit() else value
                if current_section is None:
                    site_dict[key] = value
                elif target is not None:
                    target[key] = value
                continue

            # Subscription entries created/deleted:                     0/0
            m = p5.match(line)
            if m and target is not None:
                groups = m.groupdict()
                target['subscription_entries'] = {
                    'created': int(groups['created']),
                    'deleted': int(groups['deleted']),
                }
                continue

            # Local MAC EIDs current/created/deleted:                   0/4/4
            m = p6.match(line)
            if m and target is not None:
                groups = m.groupdict()
                target['local_mac_eids'] = {
                    'current': int(groups['current']),
                    'created': int(groups['created']),
                    'deleted': int(groups['deleted']),
                }
                continue

            # EID registrations with MSI sent/withdrawn:                34/0
            m = p7.match(line)
            if m and target is not None:
                groups = m.groupdict()
                target['eid_registrations_with_msi'] = {
                    'sent': int(groups['sent']),
                    'withdrawn': int(groups['withdrawn']),
                }
                continue

            # MSI mirror entries current/created/deleted:               2/11/9
            m = p8.match(line)
            if m and target is not None:
                groups = m.groupdict()
                target['msi_mirror_entries'] = {
                    'current': int(groups['current']),
                    'created': int(groups['created']),
                    'deleted': int(groups['deleted']),
                }
                continue

            # Publications applied/dropped:                             33/1
            m = p9.match(line)
            if m and target is not None:
                groups = m.groupdict()
                target['publications'] = {
                    'applied': int(groups['applied']),
                    'dropped': int(groups['dropped']),
                }
                continue

            # MSI-tagged EID registrations received/withdrawn:          0/0
            m = p10.match(line)
            if m and target is not None:
                groups = m.groupdict()
                target['msi_tagged_eid_registrations'] = {
                    'received': int(groups['received']),
                    'withdrawn': int(groups['withdrawn']),
                }
                continue

            # DF transitions to active/to standby:      6/7
            m = p11.match(line)
            if m and target is not None:
                groups = m.groupdict()
                target['df_transitions'] = {
                    'active': int(groups['active']),
                    'standby': int(groups['standby']),
                }
                continue

            # Failovers due to access/peer:             0/10
            m = p12.match(line)
            if m and target is not None:
                groups = m.groupdict()
                target['failovers'] = {
                    'access': int(groups['access']),
                    'peer': int(groups['peer']),
                }
                continue

            # Access ports enabled/disabled by DF logic:6/17
            m = p13.match(line)
            if m and target is not None:
                groups = m.groupdict()
                target['access_ports_by_df_logic'] = {
                    'enabled': int(groups['enabled']),
                    'disabled': int(groups['disabled']),
                }
                continue

            # MSI mirror replay walks started/completed:6/6
            m = p14.match(line)
            if m and target is not None:
                groups = m.groupdict()
                target['msi_mirror_replay_walks'] = {
                    'started': int(groups['started']),
                    'completed': int(groups['completed']),
                }
                continue

            # Current active/standby IIDs:              2/2
            m = p15.match(line)
            if m and target is not None:
                groups = m.groupdict()
                target['current_iids'] = {
                    'active': int(groups['active']),
                    'standby': int(groups['standby']),
                }
                continue

        return ret_dict


class ShowLispMultihomingSiteIdValueInstanceIdValue(ShowLispMultihomingSiteIdInstanceSchema,
                                                    ShowLispMultihomingSiteIdInstanceParserBase):
    """Parser for show lisp multihoming site-id {site_id} instance-id {instance_id}"""

    cli_command = 'show lisp multihoming site-id {site_id} instance-id {instance_id}'

    def cli(self, site_id, instance_id, output=None):
        if output is None:
            output = self.device.execute(self.cli_command.format(site_id=site_id, instance_id=instance_id))
        return self._parse_output(output, default_instance_id=instance_id)


class ShowLispMultihomingSiteIdValueInstanceIdAll(ShowLispMultihomingSiteIdInstanceSchema,
                                                  ShowLispMultihomingSiteIdInstanceParserBase):
    """Parser for show lisp multihoming site-id {site_id} instance-id *"""

    cli_command = 'show lisp multihoming site-id {site_id} instance-id *'

    def cli(self, site_id, output=None):
        if output is None:
            output = self.device.execute(self.cli_command.format(site_id=site_id))
        return self._parse_output(output)


class ShowLispMultihomingSiteIdAllDatabase(ShowLispMultihomingDatabaseSuperParser):
    """Parser for show lisp multihoming site-id * database"""

    cli_command = 'show lisp multihoming site-id * database'

    def cli(self, output=None):
        if output is None:
            output = self.device.execute(self.cli_command)
        return super().cli(output=output)


class ShowLispMultihomingSiteIdValueDatabase(ShowLispMultihomingDatabaseSuperParser):
    """Parser for LISP multihoming site database commands.

    Supported commands:
        * show lisp multihoming site-id {site_id} database
        * show lisp multihoming site-id {site_id} database {prefix}
    """

    cli_command = [
        'show lisp multihoming site-id {site_id} database',
        'show lisp multihoming site-id {site_id} database {prefix}',
    ]

    def cli(self, site_id, output=None, prefix=None):
        if output is None:
            if prefix is None:
                command = self.cli_command[0].format(site_id=site_id)
            else:
                command = self.cli_command[1].format(
                    site_id=site_id, prefix=prefix)
            output = self.device.execute(command)
        return super().cli(output=output)


class ShowLispMultihomingSiteIdValueInstanceIdValueDatabase(
        ShowLispMultihomingDatabaseSuperParser):
    """Parser for LISP multihoming site instance database commands.

    Supported commands:
        * show lisp multihoming site-id {site_id} instance-id {instance_id} database
        * show lisp multihoming site-id {site_id} instance-id * database
    """

    cli_command = 'show lisp multihoming site-id {site_id} instance-id {instance_id} database'

    def cli(self, site_id, instance_id, output=None):
        if output is None:
            output = self.device.execute(self.cli_command.format(site_id=site_id, instance_id=instance_id))
        return super().cli(
            output=output, default_instance_id=instance_id)


class ShowLispMultihomingSiteIdValueServer(ShowLispSiteSuperParser):
    """Parser for LISP multihoming site server commands.

    Supported commands:
        * show lisp multihoming site-id {site_id} server
        * show lisp multihoming site-id * server
    """

    cli_command = 'show lisp multihoming site-id {site_id} server'

    def cli(self, site_id, output=None):
        if output is None:
            output = self.device.execute(self.cli_command.format(site_id=site_id))
        return super().cli(output=output)


class ShowLispMultihomingSiteIdValueInstanceIdValueServer(ShowLispSiteSuperParser):
    """Parser for LISP multihoming site instance server commands.

    Supported commands:
        * show lisp multihoming site-id {site_id} instance-id {instance_id} server
        * show lisp multihoming site-id {site_id} instance-id * server
    """

    cli_command = 'show lisp multihoming site-id {site_id} instance-id {instance_id} server'

    def cli(self, site_id, instance_id, output=None):
        if output is None:
            output = self.device.execute(self.cli_command.format(
                site_id=site_id, instance_id=instance_id))
        return super().cli(output=output)


class ShowLispMultihomingSiteIdValueInstanceIdValueServerDetail(
        ShowLispSiteDetailSuperParser):
    """Parser for LISP multihoming site instance server detail commands.

    Supported commands:
        * show lisp multihoming site-id {site_id} instance-id {instance_id} server detail
    """

    cli_command = 'show lisp multihoming site-id {site_id} instance-id {instance_id} server detail'

    def cli(self, site_id, instance_id, output=None):
        if output is None:
            output = self.device.execute(self.cli_command.format(
                site_id=site_id, instance_id=instance_id))
        return super().cli(output=output)


class ShowLispMultihomingSiteIdAllServerDetail(ShowLispSiteDetailSuperParser):
    """Parser for LISP multihoming wildcard site server detail commands.

    Supported commands:
        * show lisp multihoming site-id * server detail
    """

    cli_command = 'show lisp multihoming site-id * server detail'

    def cli(self, output=None):
        if output is None:
            output = self.device.execute(self.cli_command)
        return super().cli(output=output)


class ShowLispMultihomingSiteIdValueServerPrefix(ShowLispSiteDetailSuperParser):
    """Parser for LISP multihoming site server prefix commands.

    Supported commands:
        * show lisp multihoming site-id {site_id} server {prefix}
        * show lisp multihoming site-id {site_id} server detail
    """

    cli_command = 'show lisp multihoming site-id {site_id} server {prefix}'

    def cli(self, site_id, prefix, output=None):
        if output is None:
            output = self.device.execute(self.cli_command.format(
                site_id=site_id, prefix=prefix))
        return super().cli(output=output)
