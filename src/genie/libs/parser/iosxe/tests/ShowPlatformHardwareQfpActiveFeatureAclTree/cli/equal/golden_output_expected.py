expected_output = {
    'acl_tree_root': '0x00005e527cc92c60',
    'acls': [
        {
            'protocol': 'ipv4',
            'acl_id': 2,
            'cgid': 'acl-cg:2',
            'number_of_aces': 1,
            'number_of_hardware_instances': 1,
            'shared': {
                'qfp_number': 0,
                'reference_count': 10,
                'sbs_handle': '0x00005e527ea78c10',
                'fm_handle': 3,
            },
            'lookup_info': {
                'w0': '0x10003',
                'w1': '0x84c41',
                'w1_decimal': 543809,
            },
            'aces': [
                {
                    'class_id': 1,
                    'action': 1,
                    'action_log': 0,
                    'action_dynamic': 0,
                    'action_idle_timeout': 0,
                },
            ],
        },
        {
            'protocol': 'ipv6',
            'acl_id': 3,
            'cgid': 'acl-cg:3',
            'number_of_aces': 1,
            'number_of_hardware_instances': 1,
            'shared': {
                'qfp_number': 0,
                'reference_count': 10,
                'sbs_handle': '0x00005e527cdd4c80',
                'fm_handle': 4,
            },
            'lookup_info': {
                'w0': '0x10004',
                'w1': '0x2b08c41',
                'w1_decimal': 45124673,
            },
            'aces': [
                {
                    'class_id': 1,
                    'action': 1,
                    'action_log': 0,
                    'action_dynamic': 0,
                    'action_idle_timeout': 0,
                },
            ],
        },
    ],
}
