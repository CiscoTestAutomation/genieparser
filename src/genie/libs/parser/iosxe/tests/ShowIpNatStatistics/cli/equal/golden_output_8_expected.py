expected_output = {
    "active_translations": {
        "dynamic": 3,
        "extended": 5,
        "static": 2,
        "total": 5,
    },
    "cef_punted_pkts": 0,
    "cef_translated_pkts": 0,
    "dynamic_mappings": {
        "inside_source": {
            "id": {
                1: {
                    "access_list": "10",
                    "interface": "GigabitEthernet1/0/35",
                    "match": "access-list 10 interface GigabitEthernet1/0/35",
                    "refcount": 0,
                },
            },
        },
    },
    "expired_translations": 6,
    "hits": 27,
    "interfaces": {
        "inside": ["Vlan10", "Port-channel10", "GigabitEthernet1/0/37.10"],
        "outside": ["GigabitEthernet1/0/35"],
    },
    "misses": 0,
}
