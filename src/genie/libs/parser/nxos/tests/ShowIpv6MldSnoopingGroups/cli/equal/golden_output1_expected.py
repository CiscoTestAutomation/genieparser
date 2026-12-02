expected_output = {
    'vlan': {
        1: {
            'group': {
                '*/*': {
                    'version': '-',
                    'type': 'R',
                    'port_list': [
                        'Ethernet1/30',
                        'Ethernet1/33',
                        'Ethernet1/34',
                        'Ethernet1/41',
                    ],
                },
            },
        },
        461: {
            'group': {
                '*/*': {
                    'version': '-',
                    'type': 'R',
                    'port_list': ['Port-channel40', 'Vlan461'],
                },
                'ff1e::1:1:22': {
                    'version': 'v1',
                    'type': 'D',
                    'port_list': ['Ethernet1/5/2'],
                },
                'ff1e::1:1:23': {
                    'version': 'v1',
                    'type': 'D',
                    'port_list': ['Ethernet1/5/2'],
                },
            },
        },
    },
}
