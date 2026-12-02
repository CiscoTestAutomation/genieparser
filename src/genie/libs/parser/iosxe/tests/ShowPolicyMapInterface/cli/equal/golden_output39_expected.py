expected_output = {
    'GigabitEthernet3/0/0': {
        'service_policy': {
            'output': {
                'policy_name': {
                    'grandparent': {
                        'class_map': {
                            'class-default': {
                                'match_evaluation': 'match-any',
                                'match': ['any'],
                                'packets': 0,
                                'bytes': 0,
                                'child_policy_name': {
                                    'parent': {
                                        'class_map': {
                                            'parent-class': {
                                                'match_evaluation': 'match-all',
                                                'packets': 0,
                                                'bytes': 0,
                                                'child_policy_name': {
                                                    'child': {
                                                        'class_map': {
                                                            'child-class': {
                                                                'match_evaluation': 'match-all',
                                                                'packets': 0,
                                                                'bytes': 0,
                                                                'police': {
                                                                    'rate_bps': 1000000000,
                                                                    'burst_bytes': 31250000,
                                                                },
                                                            },
                                                        },
                                                    },
                                                },
                                            },
                                        },
                                    },
                                },
                            },
                        },
                    },
                },
            },
        },
    },
}
