expected_output = {
    'mode': {
        3: {
            'ipv4_host_table': {
                'entries': 120,
                'unit': 'K',
            },
            'lpm_table': {
                'entries': 16,
                'unit': 'k',
                'reserved': {
                    'greater_than': 65,
                    'less_than': 127,
                    'entries': 1,
                    'unit': 'k',
                },
            },
        },
        4: {
            'v4_host': {
                'entries': 16,
                'unit': 'k',
            },
            'v6_host': {
                'entries': 4,
                'unit': 'k',
            },
            'v4_lpm': {
                'entries': 128,
                'unit': 'k',
            },
            'v6_lpm': {
                'entries': 20,
                'unit': 'K',
            },
        },
    },
}
