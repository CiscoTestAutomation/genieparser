expected_output = {
    'parameters': [
        {
            'name': 'STP MST Simulate PVST',
            'type': '1',
            'local_value': ['Enabled'],
            'peer_value': ['Enabled'],
        },
        {
            'name': 'STP Port Type, Edge BPDUFilter, Edge BPDUGuard',
            'type': '1',
            'local_value': ['Normal', 'Disabled', 'Disabled'],
            'peer_value': ['Normal', 'Disabled', 'Disabled'],
        },
        {
            'name': 'STP MST Region Name',
            'type': '1',
            'local_value': ['""'],
            'peer_value': ['""'],
        },
        {
            'name': 'STP Disabled',
            'type': '1',
            'local_value': ['None'],
            'peer_value': ['None'],
        },
        {
            'name': 'STP Mode',
            'type': '1',
            'local_value': ['Rapid-PVST'],
            'peer_value': ['Rapid-PVST'],
        },
        {
            'name': 'STP Bridge Assurance',
            'type': '1',
            'local_value': ['Enabled'],
            'peer_value': ['Enabled'],
        },
        {
            'name': 'STP Loopguard',
            'type': '1',
            'local_value': ['Disabled'],
            'peer_value': ['Disabled'],
        },
        {
            'name': 'STP MST Region Instance to VLAN Mapping',
            'type': '1',
        },
        {
            'name': 'STP MST Region Revision',
            'type': '1',
            'local_value': ['0'],
            'peer_value': ['0'],
        },
        {
            'name': 'Interface-vlan admin up',
            'type': '2',
        },
        {
            'name': 'Interface-vlan routing capability',
            'type': '2',
            'local_value': ['1'],
            'peer_value': ['1'],
        },
        {
            'name': 'Xconnect Vlans',
            'type': '1',
        },
        {
            'name': 'QoS (Cos)',
            'type': '2',
            'local_value': ['[0-7]', '[]', '[]', '[]', '[]', '[]', '[]', '[]'],
            'peer_value': ['[0-7]', '[]', '[]', '[]', '[]', '[]', '[]', '[]'],
        },
        {
            'name': 'Network QoS (MTU)',
            'type': '2',
            'local_value': [
                '1500', '1500', '1500', '1500',
                '1500', '1500', '1500', '1500',
            ],
            'peer_value': [
                '1500', '1500', '1500', '1500',
                '1500', '1500', '1500', '1500',
            ],
        },
        {
            'name': 'Network Qos (Pause: T->Enabled, F->Disabled)',
            'type': '2',
            'local_value': ['F', 'F', 'F', 'F', 'F', 'F', 'F', 'F'],
            'peer_value': ['F', 'F', 'F', 'F', 'F', 'F', 'F', 'F'],
        },
        {
            'name': 'Input Queuing (Bandwidth)',
            'type': '2',
            'local_value': ['0', '0', '0', '0', '0', '0', '0', '0'],
            'peer_value': ['0', '0', '0', '0', '0', '0', '0', '0'],
        },
        {
            'name': (
                'Input Queuing (Absolute Priority: '
                'T->Enabled, F->Disabled)'
            ),
            'type': '2',
            'local_value': ['F', 'F', 'F', 'F', 'F', 'F', 'F', 'F'],
            'peer_value': ['F', 'F', 'F', 'F', 'F', 'F', 'F', 'F'],
        },
        {
            'name': 'Output Queuing (Bandwidth Remaining)',
            'type': '2',
            'local_value': ['100', '0', '0', '0', '0', '0', '0', '0'],
            'peer_value': ['100', '0', '0', '0', '0', '0', '0', '0'],
        },
        {
            'name': (
                'Output Queuing (Absolute Priority: '
                'T->Enabled, F->Disabled)'
            ),
            'type': '2',
            'local_value': ['F', 'F', 'F', 'F', 'F', 'F', 'F', 'T'],
            'peer_value': ['F', 'F', 'F', 'F', 'F', 'F', 'F', 'T'],
        },
        {
            'name': 'Allowed VLANs',
            'type': '-',
            'local_value': ['1', '100-131', '200-201'],
            'peer_value': ['1', '100-131', '200-201'],
        },
        {
            'name': 'Local suspended VLANs',
            'type': '-',
            'local_value': ['-'],
            'peer_value': ['-'],
        },
    ],
}
