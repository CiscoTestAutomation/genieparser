''' 
show switch stack-ports summary
show switch stack-ports
'''
import re

from genie.metaparser import MetaParser
from genie.metaparser.util.schemaengine import Any, Optional

# import parser utils

class ShowSwitchStackPortsSummarySchema(MetaParser):
    """Schema for ShowSwitchStackPortsSummary"""

    schema = {
        'stackports': {
            Any(): {
                'stackport_id': str,
                'port_status': str,
                Optional('neighbor'): int,
                Optional('neighbor_port'): int,
                'cable_length': str,
                'link_ok': str,
                'link_active': str,
                'sync_ok': str,
                'link_changes_count': int,
                'in_loopback': str,
            }
        }
    }

class ShowSwitchStackPortsSummary(ShowSwitchStackPortsSummarySchema):
    """
    Parser for:
        * show switch stack-ports summary
    """

    cli_command = ['show switch stack-ports summary']

    def cli(self, output=None):
        if not output:
            # get output from device
            output = self.device.execute(self.cli_command[0])
        # else:
        #     output = output

        # initial return dictionary
        ret_dict = {}

        # initial regexp pattern
        # 1/1        OK           2         50cm           Yes       Yes           Yes       1                   No
        
        # index = 0

        # 1/1        OK           2/2           50cm        Yes       Yes           Yes       1    No
        # 1/1        DOWN         NONE/NONE     No cable    No        No            No        0    Yes
        p1 = re.compile(r"^(?P<stackport_id>\S+)"
                        r" +(?P<port_status>\w+)"
                        r" +(?P<neighbor>\d+|NONE)(?:/(?P<neighbor_port>\d+|NONE))?"
                        r" +(?P<cable_length>No cable|\w+)"
                        r" +(?P<link_ok>\w+)"
                        r" +(?P<link_active>\w+)"
                        r" +(?P<sync_ok>\w+)"
                        r" +(?P<link_changes_count>\d+)"
                        r" +(?P<in_loopback>\w+)")

        for line in output.splitlines():
            line = line.strip()
               
            # Sw#/Port#  Port Status  Neighbor  Cable Length   Link OK   Link Active   Sync OK   #Changes to LinkOK  In Loopback 
            # -------------------------------------------------------------------------------------------------------------------
            # 1/1        OK           2         50cm           Yes       Yes           Yes       1                   No           
            # 1/2        OK           6         100cm          Yes       Yes           Yes       1                   No           
            # 2/1        OK           3         50cm           Yes       Yes           Yes       1                   No           
      
            m = p1.match(line)
            if m:
                stackport_id = m.groupdict()['stackport_id']
                if 'stackports' not in ret_dict:
                    ret_dict['stackports'] = {}

                if stackport_id not in ret_dict:
                    ret_dict['stackports'][stackport_id] = {}

                ret_dict['stackports'][stackport_id]['stackport_id'] = stackport_id
                ret_dict['stackports'][stackport_id]['port_status'] = m.groupdict()['port_status']
                for key in ('neighbor', 'neighbor_port'):
                    value = m.groupdict()[key]
                    if value and value != 'NONE':
                        ret_dict['stackports'][stackport_id][key] = int(value)
                ret_dict['stackports'][stackport_id]['cable_length'] = m.groupdict()['cable_length']
                ret_dict['stackports'][stackport_id]['link_ok'] = m.groupdict()['link_ok']
                ret_dict['stackports'][stackport_id]['link_active'] = m.groupdict()['link_active']
                ret_dict['stackports'][stackport_id]['sync_ok'] = m.groupdict()['sync_ok']
                ret_dict['stackports'][stackport_id]['link_changes_count'] = int(m.groupdict()['link_changes_count'])
                ret_dict['stackports'][stackport_id]['in_loopback'] = m.groupdict()['in_loopback']
                                
                continue
        return ret_dict


class ShowSwitchStackPortsSchema(MetaParser):
    """Schema for show switch stack-ports"""

    schema = {
        'switch': {
            Any(): {
                'port_1': str,
                'port_2': str,
            },
        },
    }


class ShowSwitchStackPorts(ShowSwitchStackPortsSchema):
    """Parser for show switch stack-ports"""

    cli_command = 'show switch stack-ports'

    def cli(self, output=None):
        if output is None:
            output = self.device.execute(self.cli_command)

        # 1         OK        OK
        p1 = re.compile(
            r"^(?P<switch_number>\d+)\s+(?P<port_1>\w+)\s+(?P<port_2>\w+)$")

        ret_dict = {}

        for line in output.splitlines():
            line = line.strip()
            # 1         OK        OK
            m = p1.match(line)
            if m:
                dict_val = m.groupdict()
                switch_number_var = int(dict_val['switch_number'])
                ret_dict.setdefault('switch', {})
                switch_number_dict = ret_dict['switch'].setdefault(
                    switch_number_var, {})
                switch_number_dict['port_1'] = dict_val['port_1']
                switch_number_dict['port_2'] = dict_val['port_2']
                continue

        return ret_dict

class ShowSwitchStackBandwidthSchema(MetaParser):
    """Schema for show switch stack-bandwidth"""

    schema = {
        'switch': {
            Any(): {
                'role': str,
                'stack_bw': str,
                'current_state': str,
            },
        },
    }


class ShowSwitchStackBandwidth(ShowSwitchStackBandwidthSchema):
    """Parser for show switch stack-bandwidth"""

    cli_command = 'show switch stack-bandwidth'

    def cli(self, output=None):
        if output is None:
            output = self.device.execute(self.cli_command)

        # *1       Active    160G        Ready
        #  2       Standby    N/A        Removed
        p1 = re.compile(
            r"\*?(?P<sw_no>\d+)\s+(?P<role>\w+)\s+(?P<stack_bw>[\w\/]+)\s+(?P<current_state>\w+)$")

        ret_dict = {}

        for line in output.splitlines():
            line = line.strip()
            # *1       Active    160G        Ready
            #  2       Standby    N/A        Removed
            m = p1.match(line)
            if m:
                dict_val = m.groupdict()
                sw_no_var = int(dict_val['sw_no'])
                ret_dict.setdefault('switch', {})
                sw_no_dict = ret_dict['switch'].setdefault(sw_no_var, {})
                sw_no_dict['role'] = dict_val['role']
                sw_no_dict['stack_bw'] = dict_val['stack_bw']
                sw_no_dict['current_state'] = dict_val['current_state']
                continue
            
        return ret_dict
