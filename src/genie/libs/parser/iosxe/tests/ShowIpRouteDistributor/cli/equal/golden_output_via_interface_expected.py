expected_output = {
    "entry": {
        "192.0.2.10/32": {
            "ip": "192.0.2.10",
            "mask": "32",
            "known_via": "static",
            "distance": "1",
            "metric": "0",
            "paths": {
                1: {
                    "nexthop": "198.51.100.1",
                    "interface": "Port-channel1.500",
                    "prefer_non_rib_labels": False,
                    "merge_labels": False,
                    "metric": "0",
                    "share_count": "1"
                },
                2: {
                    "nexthop": "198.51.100.2",
                    "interface": "GigabitEthernet0/1",
                    "prefer_non_rib_labels": False,
                    "merge_labels": False,
                    "metric": "3",
                    "share_count": "2"
                }
            }
        }
    },
    "total_prefixes": 2
}
