expected_output = {
    'segment_id': {
        '0000.3400.0000.0000.0001': {
            'interface': {
                'Bundle-Ether601': {
                    'next_hops': ['10.99.99.3', '10.99.99.4'],
                    'es_to_bgp_gates': 'Ready',
                    'es_to_l2fib_gates': 'Ready',
                    'main_port': {
                        'interface': 'Bundle-Ether601',
                        'interface_mac': 'd862.caa1.dc8b',
                        'if_handle': '0x78000044',
                        'state': 'Up',
                    },
                    'esi_id': '1',
                    'esi': {
                        'type': '0',
                        'value': '0000.3400.0000.0000.0001',
                    },
                    'es_import_rt': '0034.0000.0000 (from ESI)',
                    'topology': {
                        'operational': 'MH, All-active',
                        'configured': 'All-active (AApF) (default)',
                    },
                    'service_carving': 'Auto-selection',
                    'multicast': 'Disabled',
                    'peering_details': ['2', 'Nexthops'],
                    'checkpoint_info': {
                        'nexthop': [
                            '10.99.99.3 [MOD:P:00:T]',
                            '10.99.99.4 [MOD:P:00:T]',
                        ],
                    },
                    'mode': 'NTP_SCT',
                    'service_carving_results': {
                        'forwarders': 1,
                        'elected': {'num_of_total': 0},
                        'not_elected': {'num_of_total': 1, 'evi_ne': ['10']},
                    },
                    'evpn_vpws_service_carving_results': {
                        'primary': '0',
                        'backup': '0',
                        'non_df': '0',
                    },
                    'mac_flush_msg': 'STP-TCN',
                    'peering_timer': '3 sec [not running]',
                    'recovery_timer': '30 sec [not running]',
                    'carving_timer': '0 sec [not running]',
                    'remote_shg_filters': '1',
                },
            },
        },
    },
}
