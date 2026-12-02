expected_output = {
    'VPN-LEAK4': {
        'statements': {
            '1': {
                'conditions': {
                    'match_prefix_list': 'TEST-PL',
                    'match_track': 1,
                },
                'actions': {
                    'route_disposition': 'permit',
                    'set_next_hop_self': False,
                },
                'policy_routing_matches': {
                    'packets': 0,
                    'bytes': 0,
                },
            },
        },
    },
}
