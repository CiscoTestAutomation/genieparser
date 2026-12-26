import unittest
from unittest.mock import Mock

from genie.libs.parser.iosxe.show_run import (
    ShowRunAllSectionInterface,
    ShowRunInterface,
    ShowRunInterfaceAllSectionInterface,
)


class TestInterfaceHelperAddresses(unittest.TestCase):
    def test_helpers_are_indexed_per_interface(self):
        output = """interface Vlan10
 ip helper-address 192.0.2.1
 ip helper-address global 192.0.2.2
 ip helper-address vrf green 192.0.2.3
!
interface Vlan20
 ip helper-address 192.0.2.4
!
interface Vlan30
 no ip helper-address 192.0.2.5
 no shutdown
"""
        for parser, args in (
            (ShowRunInterface, {}),
            (ShowRunInterfaceAllSectionInterface, {}),
            (ShowRunAllSectionInterface, {'interface': 'Vlan'}),
        ):
            with self.subTest(parser=parser.__name__):
                result = parser(device=Mock()).parse(output=output, **args)
                interfaces = result['interfaces']
                self.assertEqual(interfaces['Vlan10']['helper_address'], {
                    1: {'ip_address': '192.0.2.1'},
                    2: {'ip_address': '192.0.2.2', 'reachable_over': 'global'},
                    3: {'ip_address': '192.0.2.3', 'reachable_over': 'vrf green'},
                })
                self.assertEqual(interfaces['Vlan20']['helper_address'], {
                    1: {'ip_address': '192.0.2.4'},
                })
                self.assertNotIn('helper_address', interfaces['Vlan30'])
