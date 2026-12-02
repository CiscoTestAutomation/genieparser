expected_output = {
    'multihoming_site_id': {
        100: {
            'eid_prefix': {
                'L2-xTRs-00064': {
                    'locator_set': 'l2mh-loc-set-100',
                    'rloc_discovery': 'auto-discover-rlocs',
                    'uptime': '1d06h',
                    'last_change': '02:17:22',
                    'domain_id': 'local',
                    'service_insertion': 'N/A',
                    'locators': {
                        '2001:db8:100:11::11': {
                            'priority': 10,
                            'weight': 10,
                            'source': 'cfg-intf',
                            'state': 'site-self, reachable',
                        },
                        '2001:db8:100:22::22': {
                            'priority': 10,
                            'weight': 10,
                            'source': 'auto-disc',
                            'state': 'site-other, unknown',
                        },
                    },
                }
            }
        }
    }
}
