expected_output = {
    'lisp_id': {
        0: {
            'multihoming_site_id': {
                100: {
                    'instance_id': {
                        1023: {
                            'mst_instance': '-',
                            'vlan': 101,
                            'multihoming_peers': {
                                '100.22.22.22': {
                                    'root_id': 'unset',
                                    'weight': 50,
                                    'reachability': 'site-self',
                                    'root_cost': '-',
                                    'root_site': 'unknown',
                                    'priority': 10,
                                },
                            },
                            'df_status': 'Off',
                            'root_port_site': 'Unknown',
                            'l2_host_count': 0,
                            'stp_tracking': 'Enabled',
                            'root_id': 'unset',
                            'root_path_cost': '-',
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
