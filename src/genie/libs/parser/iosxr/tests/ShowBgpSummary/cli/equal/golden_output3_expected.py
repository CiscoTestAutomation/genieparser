expected_output = {
    "instance": {
        "all": {
            "vrf": {
                "default": {
                    "address_family": {
                        "ipv4 unicast": {
                            "router_id": "10.255.0.1",
                            "local_as": 65001,
                            "generic_scan_interval": 60,
                            "non_stop_routing": "enabled",
                            "table_state": "active",
                            "table_id": "0xe0000000",
                            "rd_version": 7,
                            "bgp_table_version": 7,
                            "nsr_initial_initsync_version": 5,
                            "nsr_initial_init_ver_status": "reached",
                            "nsr_issu_sync_group_versions": "0/0",
                            "scan_interval": 60,
                            "operation_mode": "standalone",
                            "process": {
                                "Speaker": {
                                    "rcvtblver": 7,
                                    "brib_rib": 7,
                                    "labelver": 7,
                                    "importver": 7,
                                    "sendtblver": 7,
                                    "standbyver": 0,
                                }
                            },
                        }
                    },
                    "neighbor": {
                        "10.0.15.2": {
                            "remote_as": 65100,
                            "address_family": {
                                "ipv4 unicast": {
                                    "spk": 0,
                                    "msg_rcvd": 6,
                                    "msg_sent": 7,
                                    "tbl_ver": 7,
                                    "input_queue": 0,
                                    "output_queue": 0,
                                    "up_down": "00:02:22",
                                    "state_pfxrcd": "2",
                                }
                            },
                        }
                    },
                },
                "VRF1": {
                    "address_family": {
                        "ipv4 unicast": {
                            "bgp_vrf": "vrf1",
                            "vrf_state": "active",
                            "route_distinguisher": "65001:100",
                            "vrf_id": "0x60000001",
                            "router_id": "10.255.0.1",
                            "local_as": 65001,
                            "non_stop_routing": "enabled",
                            "table_state": "active",
                            "table_id": "0xe0011110",
                            "rd_version": 19,
                            "bgp_table_version": 1,
                            "nsr_initial_initsync_version": 18,
                            "nsr_initial_init_ver_status": "reached",
                            "nsr_issu_sync_group_versions": "0/0",
                            "operation_mode": "standalone",
                            "process": {
                                "Speaker": {
                                    "rcvtblver": 1,
                                    "brib_rib": 1,
                                    "labelver": 1,
                                    "importver": 1,
                                    "sendtblver": 1,
                                    "standbyver": 0,
                                }
                            },
                        }
                    },
                    "neighbor": {
                        "10.10.1.2": {
                            "remote_as": 65200,
                            "address_family": {
                                "ipv4 unicast": {
                                    "route_distinguisher": "65001:100",
                                    "spk": 0,
                                    "msg_rcvd": 3,
                                    "msg_sent": 4,
                                    "tbl_ver": 1,
                                    "input_queue": 0,
                                    "output_queue": 0,
                                    "up_down": "00:01:00",
                                    "state_pfxrcd": "1",
                                }
                            },
                        }
                    },
                },
            }
        }
    }
}
