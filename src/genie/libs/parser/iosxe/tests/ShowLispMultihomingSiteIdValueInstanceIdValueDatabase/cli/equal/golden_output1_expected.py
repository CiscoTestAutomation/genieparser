expected_output = {
    'multihoming_site_id': {
        600: {
            'instance_id': {
                4100: {
                    'eid_prefix': {
                        'L2-xTRs-00258': {
                            'domain_id': 'local',
                            'last_change': '01:03:47',
                            'locator_set': 'l2mh-loc-set-600',
                            'locators': {
                                '100.11.11.11': {
                                    'priority': 10,
                                    'source': 'cfg-intf',
                                    'state': 'site-self, reachable',
                                    'weight': 50,
                                },
                                '100.22.22.22': {
                                    'priority': 10,
                                    'source': 'auto-disc',
                                    'state': 'site-other, unknown',
                                    'weight': 50,
                                },
                            },
                            'rloc_discovery': 'auto-discover-rlocs',
                            'service_insertion': 'N/A',
                            'uptime': '01:08:53',
                        }
                    }
                }
            }
        }
    }
}
