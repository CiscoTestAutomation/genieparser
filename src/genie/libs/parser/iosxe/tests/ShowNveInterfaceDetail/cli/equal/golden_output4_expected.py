expected_output = {
    'admin_state': 'Up',
    'bgp_host_reachability': 'Enabled',
    'encap': 'Vxlan IPv4',
    'interface': 'nve1',
    'mcast_encap': 'Vxlan IPv4',
    'num_l2vni_cp': 1024,
    'num_l2vni_cp_auto': 0,
    'num_l2vni_dp': 0,
    'num_l3vni_cp': 1,
    'oper_state': 'Up',
    'src_intf': {
        'Loopback0': {
            'primary_ip': '1.1.1.1',
            'vrf': '0',
        },
    },
    'tunnel_intf': {
        'Tunnel1': {
            'counters': {
                'bytes_in': 1110,
                'bytes_out': 1488,
                'pkts_in': 9,
                'pkts_out': 12,
            },
        },
    },
    'tunnel_primary': 'Tunnel1',
    'vxlan_dport': 4789,
}
