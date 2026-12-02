expected_output = {
    'GigabitEthernet3/0/0': {
        'service_policy': {
            'output': {
                'policy_name': {
                    'wred-policy': {
                        'class_map': {
                            'wred-class': {
                                'match_evaluation': 'match-all',
                                'packets': 0,
                                'bytes': 0,
                            },
                        },
                    },
                },
            },
        },
    },
}
