expected_output = {
    'version': '10.7(1)',
    'bios_version': '05.54',
    'authentication': {
        'login': {
            'default': {
                'methods': [{'method': 'group', 'group': 'ise_rad_v4'}],
            },
            'console': {
                'methods': [{'method': 'local'}],
            },
        },
        'rejected': {
            'attempts': 1,
            'time_window': 10,
            'ban_time': 10,
        },
    },
    'accounting': {
        'default': {
            'methods': [{'method': 'group', 'group': 'ise_rad_v4'}],
        },
    },
}
