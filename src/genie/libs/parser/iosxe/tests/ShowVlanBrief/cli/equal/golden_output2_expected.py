expected_output = {
    "vlan": {
        "vlan10": {"vlan_name": "default", "vlan_status": "active"},
        "vlan20": {"vlan_name": "WEST:VOICE", "vlan_status": "active"},
        "vlan30": {
            "vlan_name": "EAST:DATA",
            "vlan_status": "active",
            "vlan_port": ["Gi1/0/1", "Gi1/0/2"],
        },
    }
}
