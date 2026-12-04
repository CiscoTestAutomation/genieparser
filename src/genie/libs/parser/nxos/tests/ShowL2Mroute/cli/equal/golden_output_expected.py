expected_output = {
    'l2_mroute': {
        'vlan': {
            '1': {
                'source_address': {
                    '*': {
                        'multicast_group': {
                            '*': {
                                'uptime': '22:46:48',
                                'protocol': 'igmp',
                                'route_type': 'Router ports',
                                'route_flags': 'OMF',
                                'oil_count': 1,
                                'outgoing_interface_list': {
                                    'Ethernet1/1': {
                                        'uptime': '00:05:22',
                                        'protocol': 'igmp',
                                    },
                                },
                            },
                        },
                    },
                },
            },
            '100': {
                'source_address': {
                    '0.0.0.0': {
                        'multicast_group': {
                            '239.1.0.1': {
                                'uptime': '00:05:05',
                                'protocol': 'igmp',
                                'oil_count': 1,
                                'outgoing_interface_list': {
                                    'Ethernet1/31': {
                                        'uptime': '00:05:05',
                                        'protocol': 'igmp',
                                    },
                                },
                            },
                            '239.1.0.2': {
                                'uptime': '00:05:05',
                                'protocol': 'igmp',
                                'oil_count': 1,
                                'outgoing_interface_list': {
                                    'Ethernet1/31': {
                                        'uptime': '00:05:05',
                                        'protocol': 'igmp',
                                    },
                                },
                            },
                            '239.1.0.3': {
                                'uptime': '00:05:05',
                                'protocol': 'igmp',
                                'oil_count': 1,
                                'outgoing_interface_list': {
                                    'Ethernet1/31': {
                                        'uptime': '00:05:05',
                                        'protocol': 'igmp',
                                    },
                                },
                            },
                            '239.1.0.4': {
                                'uptime': '00:05:05',
                                'protocol': 'igmp',
                                'oil_count': 1,
                                'outgoing_interface_list': {
                                    'Ethernet1/31': {
                                        'uptime': '00:05:05',
                                        'protocol': 'igmp',
                                    },
                                },
                            },
                        },
                    },
                    '*': {
                        'multicast_group': {
                            '*': {
                                'uptime': '00:08:07',
                                'protocol': 'igmp',
                                'route_type': 'Router ports',
                                'route_flags': 'OMF',
                                'oil_count': 1,
                                'outgoing_interface_list': {
                                    'Ethernet1/1': {
                                        'uptime': '00:05:43',
                                        'protocol': 'igmp',
                                    },
                                },
                            },
                        },
                    },
                },
            },
            '101': {
                'source_address': {
                    '0.0.0.0': {
                        'multicast_group': {
                            '239.1.1.1': {
                                'uptime': '00:05:10',
                                'protocol': 'igmp',
                                'oil_count': 1,
                                'outgoing_interface_list': {
                                    'Ethernet1/31': {
                                        'uptime': '00:05:10',
                                        'protocol': 'igmp',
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
