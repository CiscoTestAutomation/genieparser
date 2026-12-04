expected_output = {
    'engines': {
        'Software Crypto Engine': {
            'statistics': {
                'Create DH phase 1': {'count': 4, 'msec': 6.5},
                'Create DH shared secret': {'count': 50, 'msec': 1.8},
                'Delete DH phase 1': {'count': 2, 'msec': 0.0},
            },
        },
        'IOSXE-ESP(14)': {
            'statistics': {
                'Create IPSec SA (by keys)': {'count': 100, 'msec': 0.4},
                'Delete IPSec SA': {'count': 80, 'msec': 0.0},
            },
        },
    },
    'flow_id_space': {
        'Software Crypto Engine': {
            'total': 1000,
            'free': 1000,
            'allocation_failed': 0,
        },
    },
}
