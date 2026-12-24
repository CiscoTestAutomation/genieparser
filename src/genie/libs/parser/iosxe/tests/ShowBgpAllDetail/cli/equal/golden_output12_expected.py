expected_output = {
    "instance": {
        "default": {
            "vrf": {
                "default": {
                    "address_family": {
                        "ipv4 unicast": {
                            "prefixes": {
                                "10.1.0.0/24": {
                                    "table_version": "5",
                                    "available_path": "2",
                                    "best_path": "1",
                                    "paths": "2 available, best #1, table default",
                                    "index": {
                                        1: {
                                            "next_hop": "10.0.0.1",
                                            "gateway": "10.0.0.1",
                                            "originator": "1.1.1.1",
                                            "update_group": 1,
                                            "localpref": 100,
                                            "metric": 0,
                                            "origin_codes": "i",
                                            "status_codes": "*>",
                                            "refresh_epoch": 1,
                                            "route_info": "65000.10 33299 {27016} (65001 65002)",
                                            "route_status": "received & used",
                                            "aggregated_by_as": "65251",
                                            "aggregated_by_address": "10.160.0.61",
                                            "recipient_pathid": "0",
                                            "transfer_pathid": "0x0",
                                        },
                                        2: {
                                            "next_hop": "0.0.0.0",
                                            "gateway": "0.0.0.0",
                                            "originator": "2.2.2.2",
                                            "update_group": 1,
                                            "localpref": 100,
                                            "weight": "32768",
                                            "origin_codes": "?",
                                            "status_codes": "* ",
                                            "refresh_epoch": 2,
                                            "route_info": "Local",
                                            "recipient_pathid": "0",
                                            "transfer_pathid": "0",
                                        },
                                    },
                                },
                                "10.2.0.0/24": {
                                    "table_version": "6",
                                    "available_path": "2",
                                    "best_path": "1",
                                    "paths": "2 available, best #1, table default",
                                    "index": {
                                        1: {
                                            "next_hop": "10.0.0.2",
                                            "gateway": "10.0.0.2",
                                            "originator": "3.3.3.3",
                                            "update_group": 1,
                                            "localpref": 100,
                                            "metric": 0,
                                            "origin_codes": "i",
                                            "status_codes": "*>",
                                            "refresh_epoch": 1,
                                            "route_info": "65000.10",
                                            "imported_path_from": "100:1:10.2.0.0/24 (VRF_1)",
                                            "recipient_pathid": "0",
                                            "transfer_pathid": "0x0",
                                        },
                                        2: {
                                            "next_hop": "0.0.0.0",
                                            "gateway": "0.0.0.0",
                                            "originator": "4.4.4.4",
                                            "update_group": 1,
                                            "localpref": 100,
                                            "weight": "32768",
                                            "origin_codes": "?",
                                            "status_codes": "* ",
                                            "refresh_epoch": 2,
                                            "route_info": "Local",
                                            "recipient_pathid": "0",
                                            "transfer_pathid": "0",
                                        },
                                    },
                                },
                            }
                        }
                    }
                }
            }
        }
    }
}
