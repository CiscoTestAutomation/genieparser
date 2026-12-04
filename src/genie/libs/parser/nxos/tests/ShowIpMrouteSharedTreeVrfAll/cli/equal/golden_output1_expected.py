expected_output = {
    'vrf': {
        'default': {
            'address_family': {
                'ipv4': {
                    'multicast_group': {
                        '225.1.1.1/32': {
                            'source_address': {
                                '*': {
                                    'uptime': '11:39:19',
                                    'flags': 'ip pim static',
                                    'incoming_interface_list': {
                                        'Ethernet1/18': {
                                            'rpf_nbr': '10.1.8.1',
                                        },
                                    },
                                    'oil_count': 1,
                                    'outgoing_interface_list': {
                                        'Ethernet1/28': {
                                            'oil_uptime': '11:39:19',
                                            'oil_flags': 'static',
                                        },
                                    },
                                },
                            },
                        },
                        '232.0.0.0/8': {
                            'source_address': {
                                '*': {
                                    'uptime': '1w0d',
                                    'flags': 'ip pim',
                                    'incoming_interface_list': {
                                        'Null': {
                                            'rpf_nbr': '0.0.0.0',
                                        },
                                    },
                                    'oil_count': 0,
                                },
                            },
                        },
                    },
                },
            },
        },
        'BLUE': {
            'address_family': {
                'ipv4': {
                    'multicast_group': {
                        '225.1.1.1/32': {
                            'source_address': {
                                '*': {
                                    'uptime': '11:02:34',
                                    'flags': 'ip pim static',
                                    'incoming_interface_list': {
                                        'loopback11': {
                                            'rpf_nbr': '11.11.11.11',
                                        },
                                    },
                                    'oil_count': 1,
                                    'outgoing_interface_list': {
                                        'Ethernet1/40': {
                                            'oil_uptime': '11:02:34',
                                            'oil_flags': 'static',
                                        },
                                    },
                                },
                            },
                        },
                        '232.0.0.0/8': {
                            'source_address': {
                                '*': {
                                    'uptime': '11:02:43',
                                    'flags': 'ip pim',
                                    'incoming_interface_list': {
                                        'Null': {
                                            'rpf_nbr': '0.0.0.0',
                                        },
                                    },
                                    'oil_count': 0,
                                },
                            },
                        },
                    },
                },
            },
        },
        'RED': {
            'address_family': {
                'ipv4': {
                    'multicast_group': {
                        '225.1.1.1/32': {
                            'source_address': {
                                '*': {
                                    'uptime': '11:02:30',
                                    'flags': 'ip pim static',
                                    'incoming_interface_list': {
                                        'loopback22': {
                                            'rpf_nbr': '22.22.22.22',
                                        },
                                    },
                                    'oil_count': 1,
                                    'outgoing_interface_list': {
                                        'Ethernet1/41': {
                                            'oil_uptime': '11:02:30',
                                            'oil_flags': 'static',
                                        },
                                    },
                                },
                            },
                        },
                        '232.0.0.0/8': {
                            'source_address': {
                                '*': {
                                    'uptime': '11:02:37',
                                    'flags': 'ip pim',
                                    'incoming_interface_list': {
                                        'Null': {
                                            'rpf_nbr': '0.0.0.0',
                                        },
                                    },
                                    'oil_count': 0,
                                },
                            },
                        },
                    },
                },
            },
        },
    },
}
