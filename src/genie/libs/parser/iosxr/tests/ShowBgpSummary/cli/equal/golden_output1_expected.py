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
                        },
                        "ipv6 unicast": {
                            "router_id": "10.255.0.1",
                            "local_as": 65001,
                            "generic_scan_interval": 60,
                            "non_stop_routing": "enabled",
                            "table_state": "active",
                            "table_id": "0xe0800000",
                            "rd_version": 3,
                            "bgp_table_version": 3,
                            "nsr_initial_initsync_version": 5,
                            "nsr_initial_init_ver_status": "reached",
                            "nsr_issu_sync_group_versions": "0/0",
                            "scan_interval": 60,
                            "operation_mode": "standalone",
                            "process": {
                                "Speaker": {
                                    "rcvtblver": 3,
                                    "brib_rib": 3,
                                    "labelver": 3,
                                    "importver": 3,
                                    "sendtblver": 3,
                                    "standbyver": 0,
                                }
                            },
                        },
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
                        },
                        "2001:db8:10::2": {
                            "remote_as": 65100,
                            "address_family": {
                                "ipv6 unicast": {
                                    "spk": 0,
                                    "msg_rcvd": 4,
                                    "msg_sent": 5,
                                    "tbl_ver": 3,
                                    "input_queue": 0,
                                    "output_queue": 0,
                                    "up_down": "00:01:15",
                                    "state_pfxrcd": "1",
                                }
                            },
                        },
                    },
                }
            }
        }
    }
}
