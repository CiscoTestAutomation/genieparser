expected_output = {
    'zone_pair': {
        'private-public-zp': {
            'service_policy_inspect': {
                'smtp_policy': {
                    'class_map': {
                        'smtp_policy_smtp': {
                            'class_map_type': 'match-any',
                            'class_map_match': ['protocol smtp'],
                            'class_map_action': 'Inspect',
                        },
                        'smtp_policy_smtp_l7': {
                            'class_map_type': 'match-any',
                            'class_map_match': ['recipient invalid count gt 1'],
                            'packets': 22,
                            'bytes': 1000,
                        },
                        'class-default': {
                            'class_map_type': 'match-any',
                            'class_map_match': ['any', 'any'],
                            'class_map_action': 'Pass',
                            'packets': 0,
                            'bytes': 0,
                        },
                    },
                },
            },
        },
    },
}
