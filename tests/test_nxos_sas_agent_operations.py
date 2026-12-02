"""Synthetic SAS agent operations edge cases.

Captured outputs remain in the parser folder fixtures.
"""

import unittest
from unittest.mock import Mock
from genie.libs.parser.nxos.service_acceleration import (
    ServiceAccelerationAgentDpuHealth,
    ServiceAccelerationAgentPolicies,
)
from genie.libs.parser.nxos.docker import RunBashDockerImages, RunBashDockerPs


class TestSasAgentOperations(unittest.TestCase):
    def test_fixed_command_execution(self):
        for parser_class, command in (
            (ServiceAccelerationAgentDpuHealth,
             "service system hypershield connect session ./agwctl show_dpu"),
            (ServiceAccelerationAgentPolicies,
             "service system hypershield connect session ./agwctl policies show"),
            (RunBashDockerPs, "run bash sudo docker ps"),
            (RunBashDockerImages, "run bash sudo docker images"),
        ):
            with self.subTest(parser=parser_class.__name__):
                device = Mock()
                device.execute.return_value = ""
                parser_class(device=device).cli()
                device.execute.assert_called_once_with(command)

    def test_dpu_health_boolean_policy_sync(self):
        result = ServiceAccelerationAgentDpuHealth(device=Mock()).parse(
            output="0s true 1 192.0.2.1 elba 1.0 1.0 4 "
            "2000-01-01T00:00:04Z 0 0001-01-01T00:00:00Z "
            "0001-01-01T00:00:00Z 1 false",
        )
        self.assertIs(result["dpus"]["1"]["policy_sync"], False)
        self.assertEqual(result["dpus"]["1"]["dpu_reboot"], 4)

    def test_legacy_docker_image_columns(self):
        output = (
            "REPOSITORY       TAG       IMAGE ID       CREATED       SIZE\n"
            "example/agent    1.0       abc123def456   2 days ago    123MB"
        )
        self.assertEqual(
            RunBashDockerImages(device=Mock()).parse(
                output=output
            ),
            {
                "images": {
                    "example/agent:1.0": {
                        "repository": "example/agent",
                        "tag": "1.0",
                        "image_id": "abc123def456",
                        "created": "2 days ago",
                        "size": "123MB",
                    }
                }
            },
        )

    def test_empty_policy_table_is_observed(self):
        self.assertEqual(
            ServiceAccelerationAgentPolicies(device=Mock()).parse(
                output="No policies"
            ),
            {"policies": {}},
        )


if __name__ == "__main__":
    unittest.main()
