expected_output = {
    'total_addr_in_system': 30,
    'max_addr_limit_in_system': 8162,
    'interfaces': {
        'port-channel10': {
            'max_secure_addr_cnt': 1025,
            'current_addr_cnt': 21,
            'security_violation_cnt': 0,
            'security_action': 'Restrict',
        },
        'Ethernet1/5': {
            'max_secure_addr_cnt': 1025,
            'current_addr_cnt': 11,
            'security_violation_cnt': 0,
            'security_action': 'Shutdown',
        },
        'Ethernet1/8': {
            'max_secure_addr_cnt': 1,
            'current_addr_cnt': 0,
            'security_violation_cnt': 0,
            'security_action': 'Protect',
        },
    },
}
