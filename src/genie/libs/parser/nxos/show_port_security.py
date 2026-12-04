"""NXOS parsers for the following show commands:
    * show port-security
    * show port-security interface {interface}
"""

import re

from genie.metaparser import MetaParser
from genie.metaparser.util.schemaengine import Any, Optional


class ShowPortSecuritySchema(MetaParser):
    """Schema for show port-security."""

    schema = {
        Optional('interfaces'): {
            Any(): {
                'max_secure_addr_cnt': int,
                'current_addr_cnt': int,
                'security_violation_cnt': int,
                'security_action': str,
            }
        },
        'total_addr_in_system': int,
        'max_addr_limit_in_system': int,
    }


class ShowPortSecurity(ShowPortSecuritySchema):
    """Parser for show port-security."""

    cli_command = 'show port-security'

    def cli(self, command, output=None, **kwargs):
        if output is None:
            output = self.device.execute(command)

        ret_dict = {}

        # Total Secured Mac Addresses in System (excluding one mac per port)     : 30
        p1 = re.compile(
            r'^Total +Secured +Mac +Addresses +in +System +'
            r'\(excluding +one +mac +per +port\) *: +'
            r'(?P<total_addr_in_system>\d+)$'
        )

        # Max Addresses limit in System (excluding one mac per port) : 8162
        p2 = re.compile(
            r'^Max +Addresses +limit +in +System +'
            r'\(excluding +one +mac +per +port\) *: +'
            r'(?P<max_addr_limit_in_system>\d+)$'
        )

        # Secure Port    MaxSecureAddr  CurrentAddr  SecurityViolation  Security Action
        p3 = re.compile(
            r'^Secure +Port +MaxSecureAddr +CurrentAddr +'
            r'SecurityViolation +Security +Action$'
        )

        # (Count)       (Count)          (Count)
        p4 = re.compile(r'^\(Count\) +\(Count\) +\(Count\)$')

        # port-channel10        1025           21            0              Restrict
        # Ethernet1/5           1025           11            0              Shutdown
        p5 = re.compile(
            r'^(?P<interface>[A-Za-z][A-Za-z0-9/_.:-]*) +'
            r'(?P<max_secure_addr_cnt>\d+) +'
            r'(?P<current_addr_cnt>\d+) +'
            r'(?P<security_violation_cnt>\d+) +'
            r'(?P<security_action>\S+)$'
        )

        # ----------------------------------------------------------------------------
        p6 = re.compile(r'^-+$')

        for line in output.splitlines():
            line = line.strip()
            if not line:
                continue

            # Total Secured Mac Addresses in System (excluding one mac per port)     : 30
            m = p1.match(line)
            if m:
                groups = m.groupdict()
                ret_dict['total_addr_in_system'] = int(
                    groups['total_addr_in_system']
                )
                continue

            # Max Addresses limit in System (excluding one mac per port) : 8162
            m = p2.match(line)
            if m:
                groups = m.groupdict()
                ret_dict['max_addr_limit_in_system'] = int(
                    groups['max_addr_limit_in_system']
                )
                continue

            # Secure Port    MaxSecureAddr  CurrentAddr  SecurityViolation  Security Action
            m = p3.match(line)
            if m:
                continue

            # (Count)       (Count)          (Count)
            m = p4.match(line)
            if m:
                continue

            # port-channel10        1025           21            0              Restrict
            # Ethernet1/5           1025           11            0              Shutdown
            m = p5.match(line)
            if m:
                groups = m.groupdict()
                interface_dict = ret_dict.setdefault(
                    'interfaces', {}
                ).setdefault(groups['interface'], {})
                interface_dict.update({
                    'max_secure_addr_cnt': int(
                        groups['max_secure_addr_cnt']
                    ),
                    'current_addr_cnt': int(groups['current_addr_cnt']),
                    'security_violation_cnt': int(
                        groups['security_violation_cnt']
                    ),
                    'security_action': groups['security_action'],
                })
                continue

            # ----------------------------------------------------------------------------
            m = p6.match(line)
            if m:
                continue

        return ret_dict


class ShowPortSecurityInterfaceSchema(MetaParser):
    """Schema for show port-security interface {interface}."""

    schema = {
        'configured_port_security': str,
        'operational_port_security': str,
        'port_status': str,
        'violation_mode': str,
        'aging_time': str,
        'aging_type': str,
        'max_mac_addr': int,
        'total_mac_addr': int,
        'cfg_mac_addr': int,
        'sticky_mac_addr': int,
        'sec_violation_cnt': int,
    }


class ShowPortSecurityInterface(ShowPortSecurityInterfaceSchema):
    """Parser for show port-security interface {interface}."""

    cli_command = 'show port-security interface {interface}'

    def cli(self, command, output=None, **kwargs):
        if output is None:
            output = self.device.execute(command)

        ret_dict = {}

        # Configured Port Security   : Enabled
        p1 = re.compile(
            r'^Configured +Port +Security *: +'
            r'(?P<configured_port_security>\S+)$'
        )

        # Opertional Port Security   : Enabled
        p2 = re.compile(
            r'^Opera?tional +Port +Security *: +'
            r'(?P<operational_port_security>\S+)$'
        )

        # Port Status                : Secure UP
        p3 = re.compile(
            r'^Port +Status *: +(?P<port_status>[^\r\n]+)$'
        )

        # Violation Mode             : Shutdown
        p4 = re.compile(
            r'^Violation +Mode *: +(?P<violation_mode>\S+)$'
        )

        # Aging Time                 : 0 mins
        p5 = re.compile(
            r'^Aging +Time *: +(?P<aging_time>\d+ +\S+)$'
        )

        # Aging Type                 : Absolute
        p6 = re.compile(r'^Aging +Type *: +(?P<aging_type>\S+)$')

        # Maximum MAC Addresses      : 1025
        p7 = re.compile(
            r'^Maximum +MAC +Addresses *: +(?P<max_mac_addr>\d+)$'
        )

        # Total MAC Addresses        : 11
        p8 = re.compile(
            r'^Total +MAC +Addresses *: +(?P<total_mac_addr>\d+)$'
        )

        # Configured MAC Addresses   : 1
        p9 = re.compile(
            r'^Configured +MAC +Addresses *: +(?P<cfg_mac_addr>\d+)$'
        )

        # Sticky MAC Addresses       : 0
        p10 = re.compile(
            r'^Sticky +MAC +Addresses *: +(?P<sticky_mac_addr>\d+)$'
        )

        # Security violation count   : 0
        p11 = re.compile(
            r'^Security +violation +count *: +'
            r'(?P<sec_violation_cnt>\d+)$'
        )

        for line in output.splitlines():
            line = line.strip()
            if not line:
                continue

            # Configured Port Security   : Enabled
            m = p1.match(line)
            if m:
                groups = m.groupdict()
                ret_dict['configured_port_security'] = groups[
                    'configured_port_security'
                ]
                continue

            # Opertional Port Security   : Enabled
            m = p2.match(line)
            if m:
                groups = m.groupdict()
                ret_dict['operational_port_security'] = groups[
                    'operational_port_security'
                ]
                continue

            # Port Status                : Secure UP
            m = p3.match(line)
            if m:
                groups = m.groupdict()
                ret_dict['port_status'] = groups['port_status']
                continue

            # Violation Mode             : Shutdown
            m = p4.match(line)
            if m:
                groups = m.groupdict()
                ret_dict['violation_mode'] = groups['violation_mode']
                continue

            # Aging Time                 : 0 mins
            m = p5.match(line)
            if m:
                groups = m.groupdict()
                ret_dict['aging_time'] = groups['aging_time']
                continue

            # Aging Type                 : Absolute
            m = p6.match(line)
            if m:
                groups = m.groupdict()
                ret_dict['aging_type'] = groups['aging_type']
                continue

            # Maximum MAC Addresses      : 1025
            m = p7.match(line)
            if m:
                groups = m.groupdict()
                ret_dict['max_mac_addr'] = int(groups['max_mac_addr'])
                continue

            # Total MAC Addresses        : 11
            m = p8.match(line)
            if m:
                groups = m.groupdict()
                ret_dict['total_mac_addr'] = int(groups['total_mac_addr'])
                continue

            # Configured MAC Addresses   : 1
            m = p9.match(line)
            if m:
                groups = m.groupdict()
                ret_dict['cfg_mac_addr'] = int(groups['cfg_mac_addr'])
                continue

            # Sticky MAC Addresses       : 0
            m = p10.match(line)
            if m:
                groups = m.groupdict()
                ret_dict['sticky_mac_addr'] = int(
                    groups['sticky_mac_addr']
                )
                continue

            # Security violation count   : 0
            m = p11.match(line)
            if m:
                groups = m.groupdict()
                ret_dict['sec_violation_cnt'] = int(
                    groups['sec_violation_cnt']
                )
                continue

        return ret_dict
