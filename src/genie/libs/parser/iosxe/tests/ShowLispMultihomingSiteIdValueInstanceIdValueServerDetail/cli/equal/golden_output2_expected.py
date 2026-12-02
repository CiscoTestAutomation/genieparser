expected_output = {
    'lisp_id': {
        0: {
            'site_name': {
                'site1': {
                    'instance_id': {
                        16777214: {
                            'eid_prefix': {
                                'L2-ROOT-123-4100': {
                                    'first_registered': '00:01:11',
                                    'last_registered': '00:01:11',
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
                                        '100.11.11.11': {
                                            'port': 39252,
                                            'last_registered': '00:01:11',
                                            'proxy_reply': True,
                                            'map_notify': True,
                                            'ttl': '1d00h',
                                            'nonce': '0x2902BC79-0xF7C62CC5',
                                            'state': 'complete',
                                            'xtr_id': '0x54119694-0x42ECB454-0x6AA4AB9C-0xF07FBFAF',
                                            'l2_multihoming_site_id': 600,
                                            'domain_id': '1',
                                            'multihoming_id': '123',
                                        }
                                    },
                                    'root_id': {
                                        '32787.aa.bb.cc': {
                                            'locator': '100.11.11.11',
                                            'state': 'reachable',
                                        }
                                    },
                                    'merged_locators': {
                                        '32787.aa.bb.cc': {
                                            'locator': '100.11.11.11',
                                            'registering_etr': '100.11.11.11',
                                            'port': 39252,
                                        }
                                    },
                                }
                            }
                        }
                    }
                }
            }
        }
    }
}
