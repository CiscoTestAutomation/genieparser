expected_output = {
    'FiftyGigE1/1/3': {
        'access_vlan': '100',
        'access_vlan_name': 'VLAN0100',
        'capture_mode': False,
        'capture_vlans': 'all',
        'encapsulation': {
            'administrative_encapsulation': 'dot1q',
            'native_vlan': '1',
            'native_vlan_name': 'default',
            'operational_encapsulation': 'native',
        },
        'native_vlan_tagging': True,
        'negotiation_of_trunk': False,
        'operational_mode': 'static access',
        'private_vlan': {
            'encapsulation': 'dot1q',
            'native_vlan_tagging': True,
        },
        'protected': False,
        'pruning_vlans': '2-1001',
        'switchport_enable': True,
        'switchport_mode': 'static access',
        'trunk_vlans': 'all',
        'unknown_multicast_blocked': False,
        'unknown_unicast_blocked': False,
        'voice_vlan': 'dot1p',
    },
}
