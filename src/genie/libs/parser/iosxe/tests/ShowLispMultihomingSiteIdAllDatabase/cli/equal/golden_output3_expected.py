expected_output = {
    'multihoming_site_id': {
        100: {
            'eid_prefix': {
                'L2-xTRs-00064': {
                    'locator_set': 'l2mh-loc-set-100',
                    'rloc_discovery': 'auto-discover-rlocs',
                    'uptime': '00:02:53',
                    'last_change': '00:01:49',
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
                },
            },
        },
    },
}
