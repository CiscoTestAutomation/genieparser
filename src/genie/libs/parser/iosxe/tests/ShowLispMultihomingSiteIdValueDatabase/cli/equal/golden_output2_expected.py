expected_output = {
    'multihoming_site_id': {
        100: {
            'eid_prefix': {
                'L2-xTRs-00064': {
                    'locator_set': 'l2mh-loc-set-100',
                    'rloc_discovery': 'auto-discover-rlocs',
                    'uptime': '4d03h',
                    'last_change': '07:02:42',
                    'domain_id': 'local',
                    'service_insertion': 'N/A',
                    'locators': {
                        '2001:100:11:11::11': {
                            'priority': 10,
                            'weight': 10,
                            'source': 'cfg-intf',
                            'state': 'site-self, reachable',
                        },
                        '2001:100:22:22::22': {
                            'priority': 10,
                            'weight': 10,
                            'source': 'auto-disc',
                            'state': 'site-other, unknown',
                        },
                    },
                    'map_servers': {
                        '2001:100:88:88::88': {
                            'uptime': '07:02:42',
                            'ack': 'Yes',
                            'domain_id': '0',
                        },
                        '2001:100:99:99::99': {
                            'uptime': '03:03:26',
                            'ack': 'Yes',
                            'domain_id': '0',
                        },
                    },
                }
            }
        }
    }
}
