expected_output = {
    "address_family": {
        "ipv4_unicast": {
            "prefix": "198.51.100.0/24",
            "last_modified": "Dec 21 02:45:13.919 for 00:00:50",
            "paths": {
                "total_available_paths": 1,
                "best_path": 1,
                "path": {
                    1: {
                        "as_path": {
                            "65100": {
                                "bgp_peer_neighbor_ip": {
                                    "10.255.0.1": {
                                        "metric": 2,
                                        "bgp_peer_neighbor_ip": "10.255.0.1",
                                        "origin_neighbors_ip": "10.255.0.1",
                                        "origin_router_id": "10.255.0.1",
                                        "route_status": "Received from a RR-client",
                                        "origin_metric": 0,
                                        "localpref": 200,
                                        "origin_codes": "i",
                                        "status_codes": "*>i",
                                        "received_path_id": 0,
                                        "local_path_id": 1,
                                        "version": 7,
                                        "community": ["65001:100"],
                                    }
                                }
                            }
                        }
                    }
                },
            },
        }
    }
}
