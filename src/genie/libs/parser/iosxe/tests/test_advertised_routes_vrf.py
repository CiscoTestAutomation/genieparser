import unittest
from pathlib import Path
from unittest.mock import Mock

from genie.libs.parser.iosxe.show_bgp import ShowBgpNeighborsAdvertisedRoutes
from genie.libs.parser.iosxe.show_ip_bgp import ShowIpBgpNeighborsAdvertisedRoutes


class TestAdvertisedRoutesVrf(unittest.TestCase):
    output = (
        Path(__file__).parent
        / "ShowBgpNeighborsAdvertisedRoutes"
        / "cli"
        / "equal"
        / "golden_output1_output.txt"
    ).read_text()

    def test_explicit_vrf_needs_no_device_lookup(self):
        device = Mock()
        device.execute.side_effect = AssertionError("unexpected device lookup")
        for parser in (ShowBgpNeighborsAdvertisedRoutes, ShowIpBgpNeighborsAdvertisedRoutes):
            for vrf in ("default", "blue"):
                with self.subTest(parser=parser.__name__, vrf=vrf):
                    parsed = parser(device=device).cli(
                        neighbor="192.0.2.1", vrf=vrf,
                        address_family="ipv4 unicast", output=self.output
                    )
                    self.assertEqual(set(parsed["vrf"]), {vrf})

    def test_omitted_vrf_is_still_learned(self):
        device = Mock()
        device.execute.return_value = (
            "BGP neighbor is 192.0.2.1,  vrf blue,  remote AS 65001, external link"
        )
        parsed = ShowBgpNeighborsAdvertisedRoutes(device=device).cli(
            neighbor="192.0.2.1", address_family="ipv4 unicast", output=self.output
        )
        self.assertEqual(set(parsed["vrf"]), {"blue"})
