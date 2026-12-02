"""show_interface_counters.py
   supported commands:
     * show interface <intf> counters
     * show interface <intf> counters | begin <field> 
     * show interfaces counters errors
     * show interfaces {interface} counters errors
     * show interface {interface} counters etherchannel
    * show interfaces {tunnel} counters protocol status
    * show interfaces {interface} stat
"""

import re

from genie.metaparser import MetaParser
from genie.metaparser.util.schemaengine import Any, Optional, ListOf
from genie.libs.parser.utils.common import Common


# =================
# Schema for:
#  * 'show interface <intf> counters'
#  * 'show interface <intf> counters | begin <field>'
# =================
class ShowInterfaceCountersSchema(MetaParser):
    """Schema for show interface <intf> counters."""

    schema = {
        "port": {
            Any(): {
                Optional("inoctets"): int,
                Optional("inucastpkts"): int,
                Optional("inmcastpkts"): int,
                Optional("inbcastpkts"): int,
                Optional("outoctets"): int,
                Optional("outucastpkts"): int,
                Optional("outmcastpkts"): int,
                Optional("outbcastpkts"): int,
            }
        }
    }


# =================
# Parser for:
#  * 'show interface <intf> counters'
#  * 'show interface <intf> counters | begin <field>'
# =================
class ShowInterfaceCounters(ShowInterfaceCountersSchema):

    """Parser for show interface <intf> counters
       Parser for show interface <intf> counters | begin <field>  
    """

    cli_command = ['show interface {intf} counters','show interface {intf} counters | begin {field}']

    def cli(self, intf="",field=None,output=None):
        if output is None:
            if field is None:
                output = self.device.execute(self.cli_command[0].format(intf=intf))
            else:
                output= self.device.execute(self.cli_command[1].format(intf=intf,field=field))
        else:
            output=output
        
        if not output:
            return {}
        '''
        Sw3# show interface po60 counters
        Port        InOctets    InUcastPkts    InMcastPkts    InBcastPkts
        Po60        1066             12              14              0
        
        Port       OutOctets   OutUcastPkts   OutMcastPkts   OutBcastPkts
        Po60        39019226         539205              0              0        
        
        Sw3# show interface po60 counters | begin outUcastPkts
        Port        InOctets    InUcastPkts    InMcastPkts    InBcastPkts
        Po60        1066             12              14              0
        
        '''
            
        ###Po60        39019226         539205              0              0
        m1 = re.compile(r"[a-zA-Z]+[0-9]+")
            
        key=[]
        value=[]
        res_dict={}
        for line in output.splitlines():
            line=line.strip()
            if line:
                if m1.match(line):
                    value.append(line) ##Po60        39019226         539205              0              0
                else:
                    key.append(line) ###Port       OutOctets   OutUcastPkts   OutMcastPkts   OutBcastPkts
        
        if not key or not value:
            return {}

        # The schema requires "port" as the top-level key, regardless of
        # the interface name or the label used by the device output.
        main_key = "port"
        ##Gets the portname for port  Eg;{port:{po60:{}}} 
        port=value[0].split()[0].lower()
        
        res_dict[main_key]={}
        res_dict[main_key][port]={}
        
        for i,j in zip(key,value):
            r=i.split()[1:] ###OutOctets   OutUcastPkts   OutMcastPkts   OutBcastPkts
            l=j.split()[1:] ###39019226         539205              0              0
            for p,k in zip(r,l):
                res_dict[main_key][port][p.lower()]=int(k.lower())
        return res_dict                

# ==============================================================================
# Schema for show interfaces counters errors
# ==============================================================================
class ShowInterfacesCountersErrorsSchema(MetaParser):
    """Schema for show interfaces counters errors"""

    schema = {
        "ports": {
            Any(): {
                "align_err": int,
                "fcs_err": int,
                "xmit_err": int,
                "rcv_err": int,
                "under_size": int,
                "out_discards": int,
                "single_col": int,
                "multi_col": int,
                "late_col": int,
                "excess_col": int,
                "carri_sen": int,
                "runts": int,
                Optional("giants"): int
            }
        }
    }


class ShowInterfacesCountersErrors(ShowInterfacesCountersErrorsSchema):

    """Parser for show interfaces counters errors"""

    cli_command = ['show interfaces counters errors']

    def cli(self, output=None):
        if output is None:
            output = self.device.execute(self.cli_command[0])

        ret_dict = {}

        # Ap2/0/1                0           0           0           0       0     0
        p1 = re.compile(r'^(?P<port_name>\S+) +(?P<align_err>\d+) +(?P<fcs_err>\d+) +(?P<xmit_err>\d+) '
                        r'+(?P<rcv_err>\d+) +(?P<under_size>\d+) +(?P<out_discards>\d+)$')
        # Port         Single-Col  Multi-Col   Late-Col  Excess-Col  Carri-Sen      Runts
        p2 = re.compile(r'^Port +Single-Col +Multi-Col +Late-Col +Excess-Col +Carri-Sen +Runts( +Giants)?')
        # Ap2/0/1                0           0           0        0      0     0
        p3 = re.compile(r'^(?P<port_name>\S+) +(?P<single_col>\d+) +(?P<multi_col>\d+) +(?P<late_col>\d+) '
                        r'+(?P<excess_col>\d+) +(?P<carri_sen>\d+) +(?P<runts>\d+) *(?P<giants>\d+)?')
        extra_counters = False

        for line in output.splitlines():
            line = line.strip()
            # Ap2/0/1     0     0     0           0          0        0        m = p1.match(line)
            m = p1.match(line)
            if m and not extra_counters:
                group = m.groupdict()
                ports = ret_dict.setdefault('ports', {}).setdefault(group['port_name'], {})
                ports['align_err'] = int(group['align_err'])
                ports['fcs_err'] = int(group['fcs_err'])
                ports['xmit_err'] = int(group['xmit_err'])
                ports['rcv_err'] = int(group['rcv_err'])
                ports['under_size'] = int(group['under_size'])
                ports['out_discards'] = int(group['out_discards'])
                continue
            # Port         Single-Col  Multi-Col   Late-Col  Excess-Col  Carri-Sen      Runts
            m = p2.match(line)
            if m:
                extra_counters = True
                continue
            # Ap2/0/1           0          0        0        0       0       0      m = p1.match(line)
            m = p3.match(line)
            if m and extra_counters:
                group = m.groupdict()
                ret_dict['ports'][group['port_name']]['single_col'] = int(group['single_col'])
                ret_dict['ports'][group['port_name']]['multi_col'] = int(group['multi_col'])
                ret_dict['ports'][group['port_name']]['late_col'] = int(group['late_col'])
                ret_dict['ports'][group['port_name']]['excess_col'] = int(group['excess_col'])
                ret_dict['ports'][group['port_name']]['carri_sen'] = int(group['carri_sen'])
                ret_dict['ports'][group['port_name']]['runts'] = int(group['runts'])
                if group['giants']:
                    ret_dict['ports'][group['port_name']]['giants'] = int(group['giants'])
                continue
        return ret_dict


class ShowInterfaceCounterErrors(ShowInterfacesCountersErrors):
    """Parser for show interfaces {interface} counters errors"""

    cli_command = 'show interfaces {interface} counters errors'

    def cli(self, interface, output=None):
        if output is None:
            output = self.device.execute(self.cli_command.format(interface=interface))

        return super().cli(output=output)


class ShowInterfaceCountersEtherchannelSchema(MetaParser):
    """Schema for show interface {interface} counters etherchannel"""

    schema = {
        "port_channel": {
            Any(): {
                "inoctets": int,
                "inucastpkts": int,
                "inmcastpkts": int,
                "inbcastpkts": int,
                "outoctets": int,
                "outucastpkts": int,
                "outmcastpkts": int,
                "outbcastpkts": int,
                "port": {
                    Any(): {
                        "inoctets": int,
                        "inucastpkts": int,
                        "inmcastpkts": int,
                        "inbcastpkts": int,
                        "outoctets": int,
                        "outucastpkts": int,
                        "outmcastpkts": int,
                        "outbcastpkts": int
                    }
                }
            }
        }
    }


class ShowInterfaceCountersEtherchannel(ShowInterfaceCountersEtherchannelSchema):
    """
        Parser for show interface {interface} counters etherchannel 
    """

    cli_command = "show interface {interface} counters etherchannel"

    def cli(self, interface, output=None):
        if output is None:
            output = self.device.execute(self.cli_command.format(interface=interface))
        
        # Port               InOctets    InUcastPkts    InMcastPkts    InBcastPkts
        # Port              OutOctets   OutUcastPkts   OutMcastPkts   OutBcastPkts
        p0 = re.compile(r"^Port\s+(?P<octets>InOctets|OutOctets)\s+(?P<ucastpkts>InUcastPkts|OutUcastPkts)\s+"
                        r"(?P<mcastpkts>InMcastPkts|OutMcastPkts)\s+(?P<bcastpkts>InBcastPkts|OutBcastPkts)$")

        # Po10             1988738194         397777              0              0
        p1 = re.compile(r"^(?P<port_channel>Po\d+)\s+(?P<octets>\d+)\s+(?P<ucastpkts>\d+)\s+(?P<mcastpkts>\d+)\s+(?P<bcastpkts>\d+)$")

        # Hu1/0/25          994365640         198881              0              0
        # Fou2/0/17         994372554         198896              0              0
        p2 = re.compile(r"^(?P<port>\S+)\s+(?P<octets>\d+)\s+(?P<ucastpkts>\d+)\s+(?P<mcastpkts>\d+)\s+(?P<bcastpkts>\d+)$")

        ret_dict = {}
        for line in output.splitlines():
            line = line.strip()

            # Port               InOctets    InUcastPkts    InMcastPkts    InBcastPkts
            # Port              OutOctets   OutUcastPkts   OutMcastPkts   OutBcastPkts
            m = p0.match(line)
            if m:
                group = m.groupdict()
                octets_name = group['octets'].lower()
                ucastpkts_name = group['ucastpkts'].lower()
                mcastpkts_name = group['mcastpkts'].lower()
                bcastpkts_name = group['bcastpkts'].lower()
                continue

            # Po10             1988738194         397777              0              0
            m = p1.match(line)
            if m:
                group = m.groupdict()
                port_channel_dict = ret_dict.setdefault("port_channel", {}).setdefault(Common.convert_intf_name(group['port_channel']), {})
                port_channel_dict[octets_name] = int(group['octets'])
                port_channel_dict[ucastpkts_name] = int(group['ucastpkts'])
                port_channel_dict[mcastpkts_name] = int(group['mcastpkts'])
                port_channel_dict[bcastpkts_name] = int(group['bcastpkts'])
                continue

            # Hu1/0/25          994365640         198881              0              0
            # Fou2/0/17         994372554         198896              0              0
            m = p2.match(line)
            if m:
                group = m.groupdict()
                port_dict = port_channel_dict.setdefault("port", {}).setdefault(Common.convert_intf_name(group['port']), {})
                port_dict[octets_name] = int(group['octets'])
                port_dict[ucastpkts_name] = int(group['ucastpkts'])
                port_dict[mcastpkts_name] = int(group['mcastpkts'])
                port_dict[bcastpkts_name] = int(group['bcastpkts'])
                continue
        
        return ret_dict

class ShowInterfacesCountersPortSchema(MetaParser):
    schema = {
        "Port": {
            Any(): {
                "InOctets": int,
                "InUcastPkts": int,
                "InMcastPkts": int,
                "InBcastPkts": int,
            }
        }
    }

class ShowInterfacesCountersPort(ShowInterfacesCountersPortSchema):
    cli_command = 'show interfaces counters'

    def cli(self, output=None):
        if output is None:
            output = self.device.execute(self.cli_command)
        
        # Matching Pattern
        # Port        InOctets    InUcastPkts    InMcastPkts    InBcastPkts
        p1 = re.compile(
            r"^(?P<Port>\S+)\s+(?P<InOctets>\d+)\s+(?P<InUcastPkts>\d+)\s+(?P<InMcastPkts>\d+)\s+(?P<InBcastPkts>\d+)$"
        )

        ret_dict = {}

        for line in output.splitlines():
            line = line.strip()

            # Tw1/0/1               14937             15             81              5
            m = p1.match(line)
            if m:
                group = m.groupdict()
                port_dict = ret_dict.setdefault("Port", {}).setdefault(group['Port'], {})
                port_dict.update(
                    {
                        "InOctets": int(group["InOctets"]),
                        "InUcastPkts": int(group["InUcastPkts"]),
                        "InMcastPkts": int(group["InMcastPkts"]),
                        "InBcastPkts": int(group["InBcastPkts"]),
                    }
                )
                continue
        
        return ret_dict

class ShowInterfacesTunnelCountersProtocolStatusSchema(MetaParser):
    """Schema for show interfaces {tunnel} counters protocol status"""
    schema = {
        "interfaces": {
            Any(): {
                "protocols_allocated": ListOf(str)
            }
        }
    }

class ShowInterfacesTunnelCountersProtocolStatus(ShowInterfacesTunnelCountersProtocolStatusSchema):
    """Parser for show interfaces {tunnel} counters protocol status"""
    cli_command = "show interfaces {tunnel} counters protocol status"

    def cli(self, tunnel=None, output=None):
        if output is None:
            output = self.device.execute(self.cli_command.format(tunnel=tunnel))

        ret_dict = {}
        if not output:
            return ret_dict

        # Tunnel1: Other, IP, IPv6
        # Exclude the header line: "Protocols allocated:"
        p1 = re.compile(
            r"^\s*(?!Protocols\s+allocated\s*:)(?P<intf>\S+)\s*:\s*(?P<protocols>.+?)\s*$",
            re.IGNORECASE,
        )

        for line in output.splitlines():
            line = line.strip()
            if not line:
                continue

            m = p1.match(line)
            if not m:
                continue

            group = m.groupdict()
            intf = group["intf"]
            protocols = [p.strip() for p in group["protocols"].split(",") if p.strip()]

            interfaces_dict = ret_dict.setdefault("interfaces", {}).setdefault(intf, {})
            interfaces_dict.update({"protocols_allocated": protocols})

        return ret_dict


class ShowInterfacesInterfaceStatSchema(MetaParser):
    """Schema for show interfaces {interface} stat"""

    schema = {
        "interface": {
            Any(): {
                "switching_path": {
                    "processor": {
                        "pkts_in": int,
                        "chars_in": int,
                        "pkts_out": int,
                        "chars_out": int
                    },
                    "route_cache": {
                        "pkts_in": int,
                        "chars_in": int,
                        "pkts_out": int,
                        "chars_out": int
                    },
                    "distributed_cache": {
                        "pkts_in": int,
                        "chars_in": int,
                        "pkts_out": int,
                        "chars_out": int
                    },
                    "total": {
                        "pkts_in": int,
                        "chars_in": int,
                        "pkts_out": int,
                        "chars_out": int
                    }
                }
            }
        }
    }


class ShowInterfacesInterfaceStat(ShowInterfacesInterfaceStatSchema):
    """Parser for show interfaces {interface} stat"""

    cli_command = "show interfaces {interface} stat"

    def cli(self, interface=None, output=None):
        if output is None:
            cmd = self.cli_command.format(interface=interface)
            output = self.device.execute(cmd)

        ret_dict = {}
        if not output:
            return ret_dict

        interface_key = "{interface}" if interface is None else interface
        interface_dict = ret_dict.setdefault("interface", {}).setdefault(interface_key, {})

        #           Switching path    Pkts In   Chars In   Pkts Out  Chars Out
        p1 = re.compile(r"^\s*Switching\s+path\s+Pkts\s+In\s+Chars\s+In\s+Pkts\s+Out\s+Chars\s+Out$")

        #                Processor       1773    1168407          0          0
        p2 = re.compile(r"^\s*(?P<path>Processor|Route cache|Distributed cache|Total)\s+"
                        r"(?P<pkts_in>\d+)\s+(?P<chars_in>\d+)\s+(?P<pkts_out>\d+)\s+(?P<chars_out>\d+)$")

        switching_dict = None
        path_map = {
            "Processor": "processor",
            "Route cache": "route_cache",
            "Distributed cache": "distributed_cache",
            "Total": "total",
        }

        for line in output.splitlines():
            line = line.strip()
            if not line:
                continue

            #           Switching path    Pkts In   Chars In   Pkts Out  Chars Out
            m = p1.match(line)
            if m:
                switching_dict = interface_dict.setdefault("switching_path", {})
                continue

            #                Processor       1773    1168407          0          0
            m = p2.match(line)
            if m:
                group = m.groupdict()
                if switching_dict is None:
                    switching_dict = interface_dict.setdefault("switching_path", {})
                section = path_map.get(group["path"])
                sec_dict = switching_dict.setdefault(section, {})
                sec_dict["pkts_in"] = int(group["pkts_in"])
                sec_dict["chars_in"] = int(group["chars_in"])
                sec_dict["pkts_out"] = int(group["pkts_out"])
                sec_dict["chars_out"] = int(group["chars_out"])
                continue

        return ret_dict
