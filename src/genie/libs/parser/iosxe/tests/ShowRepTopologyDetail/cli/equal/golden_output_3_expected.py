expected_output = {
    "rep_segment_no": 50,
    "rep_segment": {
        "DEVICE_NAME": {
            "interfaces": {
                "TenGigabitEthernet0/0/6": {
                    "edge": "Intermediate",
                    "role": "Failed",
                    "vlan_status": "Reason: Physical link down",
                    "bridge_mac": "7488.bb58.39bf",
                    "port_number": "00C",
                    "port_priority": "800",
                    "neighbor_number": "Not available",
                },
                "TenGigabitEthernet0/0/7": {
                    "edge": "Intermediate",
                    "role": "Open",
                    "vlan_status": "all vlans forwarding",
                    "bridge_mac": "7488.bb58.39bf",
                    "port_number": "00D",
                    "port_priority": "800",
                    "neighbor_number": "2 / [-3]",
                },
            },
        },
    },
}
