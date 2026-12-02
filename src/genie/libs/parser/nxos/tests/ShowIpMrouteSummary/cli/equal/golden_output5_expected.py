expected_output = {
    'vrf': {
        'default': {
            'address_family': {
                'ipv4': {
                    'count_multicast_total': 701,
                    'count_multicast_starg': 0,
                    'count_multicast_sg': 700,
                    'count_multicast_starg_prefix': 1,
                    'group_count': 700,
                    'avg_source_per_group': 1.0,
                    'groups': {
                        '224.1.24.1/32': {
                            'source_count': 1,
                            'source': {
                                '192.205.38.2': {
                                    'packets': 3114,
                                    'bytes': 158814,
                                    'aps': 51,
                                    'pps': 0,
                                    'bitrate': 27.200,
                                    'bitrate_unit': 'bps',
                                    'oifs': 5,
                                }
                            }
                        }
                    }
                }
            }
        }
    }
}
