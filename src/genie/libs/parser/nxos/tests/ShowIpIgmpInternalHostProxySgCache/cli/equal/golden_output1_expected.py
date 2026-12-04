expected_output = {
    'total_host_proxy_routes': 2,
    'vrfs': {
        'default': {
            'host_proxy_routes_count': 2,
            'group': {
                '231.1.1.1': {
                    'source': {
                        '80.80.80.1': {
                            'rpf_iif': 'Ethernet1/17',
                        },
                    },
                },
                '232.9.9.9': {
                    'source': {
                        '80.80.80.1': {
                            'rpf_iif': 'Ethernet1/18',
                        },
                    },
                },
            },
        },
    },
}
