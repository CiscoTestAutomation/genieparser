expected_output = {
    "address_family": {
        "ipv4_unicast": {
            "prefix": "10.4.0.0/24",
            "last_modified": "Dec 21 02:45:13.919 for 00:00:56",
            "paths": {
                "total_available_paths": 2,
                "best_path": 1,
                "path": {
                    1: {
                        "as_path": {
                            "65001": {
                                "bgp_peer_neighbor_ip": {
                                    "10.0.15.1": {
                                        "bgp_peer_neighbor_ip": "10.0.15.1",
                                        "origin_neighbors_ip": "10.0.15.1",
                                        "origin_router_id": "10.255.0.1",
                                        "origin_metric": 50,
                                        "localpref": 100,
                                        "origin_codes": "i",
                                        "status_codes": "*>",
                                        "received_path_id": 0,
                                        "local_path_id": 1,
                                        "version": 7,
                                    }
                                }
                            }
                        }
                    },
                    2: {
                        "as_path": {
                            "65001 65001 65001": {
                                "bgp_peer_neighbor_ip": {
                                    "10.0.25.1": {
                                        "bgp_peer_neighbor_ip": "10.0.25.1",
                                        "origin_neighbors_ip": "10.0.25.1",
                                        "origin_router_id": "10.255.0.2",
                                        "origin_metric": 100,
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
