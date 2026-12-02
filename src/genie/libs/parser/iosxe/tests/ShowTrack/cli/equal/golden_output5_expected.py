expected_output = {
    'type': {
        'IPv6 route': {
            'address': '1:2:3::4',
            'prefix_length': 64,
            'state': 'Up',
            'state_description': 'static',
            'change_count': 1,
            'last_change': '00:02:53',
        },
    },
    'vrf': 'LAN-VRF6',
    'first_hop_interface_state': 'Null0',
    'tracked_by': {
        1: {
            'name': 'Route Map',
            'route_map': 'VPN-LEAK6',
        },
    },
}
