expected_output = {
    "config_updater": {
        "current_state": "Executing Get",
        "pending_local_changes": False,
        "local_config_change_count": 0,
        "last_local_config_change": "N/A",
        "next_save_scheduled": True,
        "next_save_time": "2026-11-10 21:33:12"
    },
    "latest_operation": {
        "operation": "Cloud config ready",
        "download_running_config": {
            "status": "Pass",
            "start_time": "2026-11-10 21:02:55",
            "result_time": "2026-11-10 21:03:11",
            "config_location": (
                "/flash/meraki/config_updater/"
                "monitor/dwnld_running.config"
            )
        },
        "apply_running_config": {
            "status": "Pass",
            "start_time": "2026-11-10 21:03:11",
            "result_time": "2026-11-10 21:03:12"
        },
        "get_running_config": {
            "status": "In progress",
            "start_time": "2026-11-10 21:03:12"
        },
        "get_presigned_url": {
            "status": "Not started"
        },
        "upload_config": {
            "status": "Not started"
        }
    }
}
