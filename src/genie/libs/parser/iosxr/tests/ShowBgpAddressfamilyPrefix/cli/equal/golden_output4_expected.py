expected_output = {
    "address_family": {
        "ipv4_unicast": {
            "prefix": "192.0.2.0/24",
            "last_modified": "Dec 21 03:00:00.000 for 00:05:00",
            "paths": {
                "total_available_paths": 2,
                "best_path": 1,
                "path": {
                    1: {
                        "as_path": {
                            "Local": {
                                "bgp_peer_neighbor_ip": {
                                    "10.255.0.1": {
                                        "metric": 2,
                                        "bgp_peer_neighbor_ip": "10.255.0.1",
                                        "origin_neighbors_ip": "10.255.0.1",
                                        "origin_router_id": "10.255.0.1",
                                        "route_status": "Received from a RR-client",
                                        "origin_metric": 0,
                                        "localpref": 200,
                                        "multipath": True,
                                        "origin_codes": "i",
                                        "status_codes": "*>i",
                                        "received_path_id": 0,
                                        "local_path_id": 1,
                                        "version": 12,
                                        "community": [
                                            "65001:100",
                                            "65001:200",
                                            "no-export",
                                        ],
                                        "extended_community": "RT:65001:100",
                                    }
                                }
                            }
                        }
                    },
                    2: {
                        "as_path": {
                            "65100 65200 {65300 65301}": {
                                "bgp_peer_neighbor_ip": {
                                    "10.0.25.1": {
                                        "bgp_peer_neighbor_ip": "10.0.25.1",
                                        "origin_neighbors_ip": "10.0.25.1",
                                        "origin_router_id": "10.255.0.2",
                                        "localpref": 100,
                                        "origin_codes": "i",
                                        "status_codes": "*",
                                        "received_path_id": 0,
                                        "local_path_id": 0,
                                        "version": 0,
                                    }
                                }
                            }
                        }
                    },
                },
            },
        }
    }
}
