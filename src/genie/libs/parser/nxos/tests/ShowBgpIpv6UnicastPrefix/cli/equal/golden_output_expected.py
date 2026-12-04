expected_output = {
    'instance': {
        'default': {
            'vrf': {
                'default': {
                    'address_family': {
                        'ipv6 unicast': {
                            'prefix': {
                                '2001:DB8:1::1/64': {
                                    'prefix': '2001:DB8:1::1/64',
                                    'prefixversion': 13,
                                    'totalpaths': 2,
                                    'bestpathnr': 1,
                                    'flag_code': '0x08041a',
                                    'on_xmitlist': True,
                                    'in_u6rib': True,
                                    'best_u6rib_route': True,
                                    'in_hw': True,
                                    'path': {
                                        1: {
                                            'pathnr': 0,
                                            'advertised_path_id': 1,
                                            'pathtype': 'internal',
                                            'pathvalid': True,
                                            'pathbest': True,
                                            'imported_from': (
                                                '192.168.3.3:3:'
                                                '2001:DB8:1::1/64'
                                            ),
                                            'imported_from_vrf': 'vni100',
                                            'as_path': '150',
                                            'as_path_source': 'external',
                                            'ipnexthop': '::ffff:192.168.1.0',
                                            'nexthopmetric': 81,
                                            'neighbor': '192.168.101.101',
                                            'neighborid': '192.168.101.101',
                                            'origin': 'incomplete',
                                            'med': 0,
                                            'localpref': 100,
                                            'weight': 0,
                                            'inlabel': 100,
                                            'extcommunity': [
                                                'RT:100:100',
                                                'ENCAP:8',
                                                'Router MAC:5254.004e.a437',
                                            ],
                                            'originatorid': '192.168.1.0',
                                            'clusterlist': [
                                                '192.168.101.101',
                                            ],
                                            'advertisedto': [
                                                '30::2',
                                            ],
                                        },
                                        2: {
                                            'pathnr': 1,
                                            'advertised_path_id': 2,
                                            'pathtype': 'external',
                                            'pathvalid': True,
                                            'pathbest': False,
                                            'as_path': '65000',
                                            'as_path_source': 'external',
                                            'ipnexthop': '2001:DB8:2::1',
                                            'nexthopmetric': 0,
                                            'neighbor': '2001:DB8:2::2',
                                            'neighborid': '192.168.102.102',
                                            'origin': 'igp',
                                            'med': 10,
                                            'localpref': 100,
                                            'weight': 0,
                                            'not_advertised': True,
                                        },
                                    },
                                },
                            },
                        },
                    },
                },
            },
        },
    },
}
