expected_output = {
    '20': {
        'name': '20',
        'type': 'ipv4-acl-type',
        'acl_type': 'standard',
        'aces': {
            '10': {
                'name': '10',
                'actions': {
                    'forwarding': 'permit',
                    'logging': 'log-syslog',
                },
                'matches': {
                    'l3': {
                        'ipv4': {
                            'protocol': 'ipv4',
                            'source_network': {
                                '12.0.0.0 0.0.0.255': {
                                    'source_network': '12.0.0.0 0.0.0.255',
                                },
                            },
                        },
                    },
                },
                'statistics': {
                    'matched_packets': '20',
                },
            },
        },
    },
}
