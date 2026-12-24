expected_output = {
    "instance": {
        "all": {
            "vrf": {
                "default": {
                    "address_family": {
                        "ipv4 unicast": {
                            "router_id": "10.255.0.3",
                            "local_as": 65001,
                            "generic_scan_interval": 60,
                            "non_stop_routing": "enabled",
                            "table_state": "active",
                            "table_id": "0xe0000000",
                            "rd_version": 9,
                            "bgp_table_version": 9,
                            "nsr_initial_initsync_version": 8,
                            "nsr_initial_init_ver_status": "not reached",
                            "nsr_issu_sync_group_versions": "0/0",
                            "scan_interval": 60,
                            "operation_mode": "standalone",
                            "process": {
                                "Speaker": {
                                    "rcvtblver": 9,
                                    "brib_rib": 9,
                                    "labelver": 9,
                                    "importver": 9,
                                    "sendtblver": 9,
                                    "standbyver": 0,
                                }
                            },
                        }
                    },
                    "neighbor": {
                        "10.255.0.1": {
                            "remote_as": 65001,
                            "address_family": {
                                "ipv4 unicast": {
                                    "spk": 0,
                                    "msg_rcvd": 5,
                                    "msg_sent": 6,
                                    "tbl_ver": 9,
                                    "input_queue": 0,
                                    "output_queue": 0,
                                    "up_down": "00:01:50",
                                    "state_pfxrcd": "2",
                                }
                            },
                        },
                        "10.255.0.2": {
                            "remote_as": 65001,
                            "address_family": {
                                "ipv4 unicast": {
                                    "spk": 0,
                                    "msg_rcvd": 7,
                                    "msg_sent": 6,
                                    "tbl_ver": 9,
                                    "input_queue": 0,
                                    "output_queue": 0,
                                    "up_down": "00:01:49",
                                    "state_pfxrcd": "0",
                                }
                            },
                        },
                        "10.255.0.4": {
                            "remote_as": 65001,
                            "address_family": {
                                "ipv4 unicast": {
                                    "spk": 0,
                                    "msg_rcvd": 5,
                                    "msg_sent": 6,
                                    "tbl_ver": 9,
                                    "input_queue": 0,
                                    "output_queue": 0,
                                    "up_down": "00:01:51",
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
