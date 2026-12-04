expected_output = {
    "total_policies": 89,
    "policies": {
        "SmartSwitchNetworkPolicy/default/vxlan-np-allow-vrf-vxlan-9007": {
            "rules": [
                {
                    "rule_number": 1,
                    "action": "Allow",
                    "rule_name": "6a4e725bc9fb21eecae1ae165eecf9559c752cb31609e312008d041baccecca9",
                    "source": {"cidrs": ["0.0.0.0/0"], "vrf": "vxlan-9007"},
                    "destination": {
                        "cidrs": ["0.0.0.0/0"],
                        "vrf": "vxlan-9007",
                        "protocols": [
                            "POLICY_PROTOCOL_TCP",
                            "POLICY_PROTOCOL_UDP",
                        ],
                        "ports": ["0-65535", "0-65535"],
                    },
                },
                {
                    "rule_number": 2,
                    "action": "Allow",
                    "rule_name": "f20575c6d8728e0c69940b0a5e04b96140385eed0cc139b9dc39b6560104f760",
                    "source": {"cidrs": ["::/0"], "vrf": "vxlan-9007"},
                    "destination": {
                        "cidrs": ["::/0"],
                        "vrf": "vxlan-9007",
                        "protocols": [
                            "POLICY_PROTOCOL_TCP",
                            "POLICY_PROTOCOL_UDP",
                        ],
                        "ports": ["0-65535", "0-65535"],
                    },
                },
            ],
            "total_rules": 2,
        }
    },
}
