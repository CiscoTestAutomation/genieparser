expected_output = {
    'lisp_id': {
        0: {
            'site_name': {
                'site_uci': {
                    'instance_id': {
                        16777214: {
                            'eid_prefix': {
                                'L2-xTRs-00064': {
                                    'first_registered': '4d08h',
                                    'last_registered': '00:18:08',
                                    'routing_table_tag': 0,
                                    'origin': 'Dynamic, more specific of all-named-services',
                                    'merge_active': 'Yes',
                                    'proxy_reply': 'Yes',
                                    'skip_publication': 'No',
                                    'force_withdraw': 'No',
                                    'ttl': '1d00h',
                                    'state': 'complete',
                                    'extranet_iid': 'Unspecified',
                                    'registration_erros': {
                                        'authentication_failures': 0,
                                        'allowed_locators_mismatch': 0,
                                    },
                                    'etr': {
                                        '2001:100:11:11::11': {
                                            'port': 34630,
                                            'last_registered': '00:18:08',
                                            'proxy_reply': True,
                                            'map_notify': True,
                                            'ttl': '1d00h',
                                            'nonce': '0x418BF025-0xE6FE5DC2',
                                            'state': 'complete',
                                            'xtr_id': '0x0F25BB34-0x199734E1-0x43B1A4EC-0xA76D1A88',
                                            'domain_id': '3185129776',
                                            'multihoming_id': '14640',
                                            'locators': {
                                                '2001:100:11:11::11': {
                                                    'local': 'yes',
                                                    'state': 'up',
                                                    'priority': 10,
                                                    'weight': 10,
                                                    'scope': 'IPv6',
                                                    'rdp': '[-]',
                                                },
                                            },
                                        },
                                        '2001:100:22:22::22': {
                                            'port': 33043,
                                            'last_registered': '00:18:08',
                                            'proxy_reply': True,
                                            'map_notify': True,
                                            'ttl': '1d00h',
                                            'nonce': '0x64DF7D54-0xD7F9B88E',
                                            'state': 'complete',
                                            'xtr_id': '0xA7035F3A-0xEE5F14C8-0x8E38D123-0xFFC81561',
                                            'domain_id': '3185129776',
                                            'multihoming_id': 'unspecified',
                                            'locators': {
                                                '2001:100:22:22::22': {
                                                    'local': 'yes',
                                                    'state': 'up',
                                                    'priority': 10,
                                                    'weight': 10,
                                                    'scope': 'IPv6',
                                                    'rdp': '[-]',
                                                },
                                            },
                                        },
                                    },
                                    'merged_locators': {
                                        '2001:100:11:11::11': {
                                            'local': 'yes',
                                            'state': 'up',
                                            'priority': 10,
                                            'weight': 10,
                                            'scope': 'IPv6',
                                            'reg_etr': '2001:100:11:11::11',
                                            'port': 34630,
                                            'rdp': '[-]',
                                        },
                                        '2001:100:22:22::22': {
                                            'local': 'yes',
                                            'state': 'up',
                                            'priority': 10,
                                            'weight': 10,
                                            'scope': 'IPv6',
                                            'reg_etr': '2001:100:22:22::22',
                                            'port': 33043,
                                            'rdp': '[-]',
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