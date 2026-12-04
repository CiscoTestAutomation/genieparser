expected_output = {
    'type': {
        'IP route': {
            'address': '192.168.1.0',
            'mask': '255.255.255.0',
            'state': 'Up',
            'state_description': 'connected',
            'change_count': 4,
            'last_change': '2d01h',
        },
    },
    'vrf': 'LAN-VRF4',
    'first_hop_interface_state': 'Loopback20',
    'tracked_by': {
        1: {
            'name': 'Route Map',
            'route_map': 'VPN-LEAK4',
        },
    },
}
