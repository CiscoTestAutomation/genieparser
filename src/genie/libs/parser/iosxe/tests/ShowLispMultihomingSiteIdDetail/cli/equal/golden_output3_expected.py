expected_output = {
    'lisp_id': {
        0: {
            'multihoming_site_id': {
                100: {
                    'mode': 'Single-Active',
                    'peer_sync': 'Enabled',
                    'stp_tracking': 'Enabled',
                    'interfaces': ['Et0/3'],
                    'interface_status': 'Up',
                    'l2_host_count': 0,
                    'multihoming_peers': {
                        '100.11.11.11': {
                            'priority': 10,
                            'weight': 50,
                            'source': 'cfg-intf',
                            'state': 'site-self, reachable',
                        },
                        '100.22.22.22': {
                            'priority': 254,
                            'weight': 50,
                            'source': 'map-notif',
                            'state': 'reachable',
                        },
                    },
                    'df_status': {
                        'active': '1023,1024',
                        'standby': 'None',
                    },
                },
            },
        },
    },
}