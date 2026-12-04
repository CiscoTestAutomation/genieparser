expected_output = {
    "acl1": {
        "name": "acl1",
        "type": "ipv4-acl-type",
        "acl_type": "role-based",
        "aces": {
            "10": {
                "name": "10",
                "actions": {"forwarding": "permit", "logging": "log-none"},
                "matches": {
                    "l3": {"ipv4": {"protocol": "icmp"}},
                    "l4": {"icmp": {"established": False}},
                },
                "statistics": {"matched_packets": 5},
            },
            "20": {
                "name": "20",
                "actions": {"forwarding": "deny"},
                "matches": {"l3": {"ipv4": {"protocol": "udp"}}},
            },
        },
    }
}
