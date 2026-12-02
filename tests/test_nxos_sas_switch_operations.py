"""Synthetic SAS switch operations edge cases.

Captured outputs remain in the parser folder fixtures.
"""

import unittest
from unittest.mock import Mock
from genie.libs.parser.nxos.show_service_acceleration import (
    ShowServiceAccelerationStatus,
    ShowServiceAccelerationHaStatus,
    ShowServiceAccelerationAgentStatus,
    ShowSasConsistencyChecker,
)
from genie.libs.parser.nxos.show_interface import ShowInterface, ShowInterfaceCountersBrief
from genie.libs.parser.nxos.show_lag import ShowPortChannelDatabase


class TestSasSwitchOperations(unittest.TestCase):
    def test_status_command_selection(self):
        device = Mock()
        device.execute.return_value = "Service System: hypershield\n"
        parser = ShowServiceAccelerationStatus(device=device)
        for detail, command in (
            (None, "show service-acceleration status"),
            ("detail", "show service-acceleration status detail"),
            ("details", "show service-acceleration status details"),
        ):
            with self.subTest(detail=detail):
                parser.parse(detail=detail)
                device.execute.assert_called_with(command)
        device.execute.reset_mock()
        with self.assertRaises(ValueError):
            parser.parse(detail="unsupported")
        device.execute.assert_not_called()

    def test_fixed_status_command_execution(self):
        for parser_class, command in (
            (ShowServiceAccelerationHaStatus,
             "show service-acceleration high-availability status"),
            (ShowServiceAccelerationAgentStatus,
             "show system internal service-acceleration agent status"),
        ):
            with self.subTest(parser=parser_class.__name__):
                device = Mock()
                device.execute.return_value = ""
                parser_class(device=device).cli()
                device.execute.assert_called_once_with(command)

    def test_parameterized_command_selection(self):
        for parser_class, arguments, command in (
            (ShowInterfaceCountersBrief, {"interface": "spo512"},
             "show interface spo512 counters brief"),
            (ShowSasConsistencyChecker, {"vrf": "tenant-a"},
             "show consistency-checker service-acceleration vrf tenant-a"),
            (ShowSasConsistencyChecker, {"vlan": "100-102"},
             "show consistency-checker service-acceleration vlan 100-102"),
        ):
            with self.subTest(command=command):
                device = Mock()
                device.execute.return_value = ""
                parser_class(device=device).cli(**arguments)
                device.execute.assert_called_once_with(command)
        for arguments in ({}, {"vrf": "tenant-a", "vlan": "100"}):
            device = Mock()
            with self.assertRaises(ValueError):
                ShowSasConsistencyChecker(device=device).cli(**arguments)
            device.execute.assert_not_called()

    def test_failure_and_warning_checks_are_retained(self):
        result = ShowSasConsistencyChecker(device=Mock()).parse(
            output="SAS MODULE AFFINITY CONSISTENCY\n"
            "SUCCESS: first check\nFAILURE: second check\nWARNING: third",
        )
        self.assertEqual(
            [c["status"] for c in result["checks"]],
            ["SUCCESS", "FAILURE", "WARNING"],
        )

    def test_interface_dpu_mapping_is_additive(self):
        result = ShowInterface(device=Mock()).parse(
            command="show interface",
            output=(
                "Service-Ethernet1/1/1 is up\n"
                "admin state is up, Dedicated Interface\n"
                "  Hardware: Service Ethernet, DPU-2\n"
            ),
        )
        self.assertEqual(len(result), 1)
        fields = next(iter(result.values()))
        self.assertEqual(fields["service_acceleration_dpu"], 2)
        self.assertEqual(fields["oper_status"], "up")

    def test_service_port_database(self):
        output = (
            "Service-Port-Channel512\n"
            "Last membership update is successful\n"
            "1 ports in total, 1 ports up\n"
            "First operational port is Service-Ethernet1/1/1\n"
            "Age of the port-channel is 0d:00h:01m:00s\n"
            "Time since last bundle is 0d:00h:00m:30s\n"
            "Last bundled member is Service-Ethernet1/1/1\n"
            "Ports: Service-Ethernet1/1/1 [on] [up] *\n"
        )
        device = Mock()
        device.execute.return_value = output
        parser = ShowPortChannelDatabase(device=device)
        result = parser.parse()
        device.execute.assert_called_once_with("show port-channel database")
        self.assertIn("Service-port-channel512", result["interfaces"])
        self.assertEqual(parser.cli(output), result)



if __name__ == "__main__":
    unittest.main()
