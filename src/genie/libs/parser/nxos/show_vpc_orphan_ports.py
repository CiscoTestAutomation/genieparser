"""show_vpc_orphan_ports.py

Parser for the following show commands:
    * show vpc orphan-ports
"""

# Python
import re

# Metaparser
from genie.metaparser import MetaParser
from genie.metaparser.util.schemaengine import Any, ListOf

# import parser utils
from genie.libs.parser.utils.common import Common


# ========================================
# Schema for "show vpc orphan-ports"
# ========================================

class ShowVpcOrphanPortsSchema(MetaParser):
    """Schema for "show vpc orphan-ports" """

    schema = {
        'vlans': {
            Any(): {
                'orphan_ports': ListOf(str),
            },
        },
    }


# ========================================
# Parser for "show vpc orphan-ports"
# ========================================

class ShowVpcOrphanPorts(ShowVpcOrphanPortsSchema):
    """Parser for "show vpc orphan-ports" """

    cli_command = "show vpc orphan-ports"

    def cli(self, output=None):
        if output is None:
            output = self.device.execute(self.cli_command)

        ret_dict = {}

        # VLAN           Orphan Ports
        p1 = re.compile(r'^VLAN +Orphan +Ports$')

        # -------        -------------------------
        p2 = re.compile(r'^-+ +-+$')

        # 1              Eth1/18, Eth3/23
        p3 = re.compile(
            r'^(?P<vlan>\d+) +(?P<orphan_ports>[A-Za-z0-9/, .:-]+)$'
        )

        for line in output.splitlines():
            line = line.strip()
            if not line:
                continue

            # VLAN           Orphan Ports
            m = p1.match(line)
            if m:
                continue

            # -------        -------------------------
            m = p2.match(line)
            if m:
                continue

            # 1              Eth1/18, Eth3/23
            m = p3.match(line)
            if m:
                groups = m.groupdict()
                vlan = int(groups['vlan'])
                orphan_ports = [
                    Common.convert_intf_name(port.strip())
                    for port in groups['orphan_ports'].split(',')
                ]

                vlan_dict = ret_dict.setdefault(
                    'vlans', {}
                ).setdefault(vlan, {})
                vlan_dict.update({'orphan_ports': orphan_ports})
                continue

        return ret_dict
