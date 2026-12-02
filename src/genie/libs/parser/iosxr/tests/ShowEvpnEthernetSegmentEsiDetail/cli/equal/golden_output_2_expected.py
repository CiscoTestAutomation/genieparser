expected_output = {
    'segment_id': {
        '0000.3400.0000.0000.0001': {
            'interface': {
                'Bundle-Ether601': {
                    'carving_timer': '0 sec [not running]',
                    'checkpoint_info': {
                        'nexthop': ['10.99.99.3 [MOD:P:00:T]', '10.99.99.4 [MOD:P:00:T]'],
                    },
                    'es_import_rt': '0034.0000.0000 (from ESI)',
                    'es_to_bgp_gates': 'Ready',
                    'es_to_l2fib_gates': 'Ready',
                    'esi': {
                        'type': '0',
                        'value': '0000.3400.0000.0000.0001',
                    },
                    'esi_id': '1',
                    'evpn_vpws_service_carving_results': {
                        'backup': '0',
                        'non_df': '0',
                        'primary': '0',
                    },
                    'mac_flush_msg': 'STP-TCN',
                    'main_port': {
                        'if_handle': '0x78000034',
                        'interface': 'Bundle-Ether601',
                        'interface_mac': '10e6.7689.0881',
                        'state': 'Up',
                    },
                    'mode': 'NTP_SCT',
                    'multicast': 'Disabled',
                    'next_hops': ['10.99.99.3', '10.99.99.4'],
                    'peering_details': ['2', 'Nexthops'],
                    'peering_timer': '3 sec [not running]',
                    'recovery_timer': '30 sec [not running]',
                    'remote_shg_filters': '1',
                    'service_carving': 'Auto-selection',
                    'service_carving_results': {
                        'elected': {
                            'num_of_total': 1,
                        },
                        'forwarders': 1,
                        'not_elected': {
                            'num_of_total': 0,
                        },
                    },
                    'topology': {
                        'configured': 'All-active (AApF) (default)',
                        'operational': 'MH, All-active',
                    },
                },
            },
        },
    },
}
