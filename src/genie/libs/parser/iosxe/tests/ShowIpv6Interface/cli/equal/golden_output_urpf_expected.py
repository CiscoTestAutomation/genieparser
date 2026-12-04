expected_output = {
    "GigabitEthernet0/0/0": {
        "enabled": False,
        "oper_status": "down",
        "ipv6": {
            "FE80::72EA:1AFF:FEB5:49B0": {
                "ip": "FE80::72EA:1AFF:FEB5:49B0",
                "origin": "link_layer",
                "status": "tentative"
            },
            "enabled": False
        },
        "autoconf": True,
        "addresses_config_method": "stateless autoconfig",
        "unicast_rpf": {
            "mode": "rx",
            "acl": "v6acl",
            "verification_drops_process": 0,
            "verification_drops_cef": 10,
            "suppressed_verification_drops_process": 0,
            "suppressed_verification_drops_cef": 20,
        }
    }
}
