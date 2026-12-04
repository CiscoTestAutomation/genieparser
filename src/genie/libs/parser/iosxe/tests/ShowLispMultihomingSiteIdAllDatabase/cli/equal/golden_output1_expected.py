expected_output = {
    'multihoming_site_id': {
        600: {
            'eid_prefix': {
                'L2-xTRs-00258': {
                    'locator_set': 'l2mh-loc-set-600',
                    'rloc_discovery': 'auto-discover-rlocs',
                    'uptime': '01:44:06',
                    'last_change': '01:39:00',
                    'domain_id': 'local',
                    'service_insertion': 'N/A',
                    'locators': {
                        '100.11.11.11': {
                            'priority': 10,
                            'weight': 50,
                            'source': 'cfg-intf',
                            'state': 'site-self, reachable',
                        },
                        '100.22.22.22': {
                            'priority': 10,
                            'weight': 50,
                            'source': 'auto-disc',
                            'state': 'site-other, unknown',
                        },
                    },
                }
            }
        },
        700: {
            'eid_prefix': {
                'L2-xTRs-002BC': {
                    'locator_set': 'l2mh-loc-set-700',
                    'rloc_discovery': 'auto-discover-rlocs',
                    'uptime': '01:44:06',
                    'last_change': '01:39:00',
                    'domain_id': 'local',
                    'service_insertion': 'N/A',
                    'locators': {
                        '100.11.11.11': {
                            'priority': 10,
                            'weight': 50,
                            'source': 'cfg-intf',
                            'state': 'site-self, reachable',
                        },
                        '100.22.22.22': {
                            'priority': 10,
                            'weight': 50,
                            'source': 'auto-disc',
                            'state': 'site-other, unknown',
                        },
                    },
                }
            }
        },
    }
}
