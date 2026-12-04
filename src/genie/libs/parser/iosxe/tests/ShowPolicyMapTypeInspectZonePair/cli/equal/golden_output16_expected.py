expected_output = {
    'zone_pair': {
        'private-public-zp': {
            'service_policy_inspect': {
                'pop3_policy': {
                    'class_map': {
                        'pop3_policy_pop3': {
                            'class_map_type': 'match-any',
                            'class_map_match': ['protocol pop3'],
                            'class_map_action': {
                                'Inspect': {
                                    'packet_type': {
                                        'pop3': {
                                            'switch1_type': 'process switch',
                                            'switch2_type': 'fast switch',
                                            'packets_in_switch1': 0,
                                            'packets_in_switch2': 52,
                                        },
                                    },
                                    'sessions_since_startup_or_reset': 2,
                                    'current_session_counts_estab': 0,
                                    'current_session_counts_half_open': 0,
                                    'current_session_counts_terminating': 0,
                                    'maxever_session_counts_estab': 0,
                                    'maxever_session_counts_half_open': 0,
                                    'maxever_session_counts_terminating': 0,
                                    'last_session_created': '00:00:04',
                                    'last_statistic_reset': 'never',
                                    'last_session_creation_rate': 2,
                                    'last_half_open_session_total': 0,
                                },
                            },
                        },
                        'pop3_policy_pop3_l7': {
                            'class_map_type': 'match-any',
                            'class_map_match': ['invalid-command', 'login clear-text'],
                            'total_packets': 3,
                            'total_bytes': 175,
                        },
                        'class-default': {
                            'class_map_type': 'match-any',
                            'class_map_match': ['any', 'any'],
                            'total_packets': 4,
                            'total_bytes': 269,
                            'class_map_action': {
                                'Pass': {
                                    'total_packets': 0,
                                    'total_bytes': 0,
                                },
                            },
                        },
                    },
                },
            },
        },
    },
}
