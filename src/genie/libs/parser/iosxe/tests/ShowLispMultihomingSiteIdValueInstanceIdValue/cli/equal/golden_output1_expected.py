expected_output = {
    'lisp_id': {
        0: {
            'multihoming_site_id': {
                600: {
                    'instance_id': {
                        1101: {
                            'mst_instance': '-',
                            'vlan': 101,
                            'multihoming_peers': {
                                '100.11.11.11': {
                                    'root_id': '32869.AABB.CC00.6F00',
                                    'weight': 50,
                                    'reachability': 'site-self',
                                    'root_cost': 0,
                                    'root_site': 'none',
                                    'priority': 10,
                                },
                                '100.22.22.22': {
                                    'root_id': '32869.AABB.CC00.6F00',
                                    'weight': 50,
                                    'reachability': 'reachable',
                                    'root_cost': 200,
                                    'root_site': '600',
                                    'priority': 10,
                                },
                            },
                            'df_status': 'Standby',
                            'root_port_site': 'None',
                            'l2_host_count': 0,
                            'stp_tracking': 'Enabled',
                            'root_id': '32869.AABB.CC00.6F00',
                            'root_path_cost': 0,
                            'interfaces': ['Et0/3'],
                            'mode': 'Single-Active',
                            'peer_sync': 'Enabled',
                            'interface_status': 'Up',
                        },
                    },
                },
            },
        },
    },
}
