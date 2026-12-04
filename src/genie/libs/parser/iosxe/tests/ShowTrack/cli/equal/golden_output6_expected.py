expected_output = {
    'type': {
        'IP route': {
            'address': '1.2.3.0',
            'mask': '255.255.255.0',
            'state': 'Up',
            'state_description': 'static',
            'change_count': 2,
            'last_change': '01:01:07',
        },
    },
    'vrf': 'LAN-VRF4',
    'first_hop_interface_state': 'Null0',
    'tracked_by': {
        1: {
            'name': 'Route Map',
            'route_map': 'VPN-LEAK4',
        },
    },
}
