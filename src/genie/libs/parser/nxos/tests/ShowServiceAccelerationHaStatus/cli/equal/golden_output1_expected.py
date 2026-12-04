expected_output = {
    "service_system": "hypershield",
    "ha_source_interface": "loopback1000",
    "ha_source_ip": "198.18.0.19",
    "ha_admin_state": "no-shutdown",
    "agent_service": "Firewall",
    "agent_status": "not-ready",
    "agent_ha_status": "unavailable",
    "peers": [
        {
            "peer_ip": "198.18.0.20",
            "peer_service_state": "ready",
            "ha_state": "ha-unavailable",
            "reason": "local service failure",
        }
    ],
}
