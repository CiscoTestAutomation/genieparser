--------------------------------------------------------------------------------
                            Fix
--------------------------------------------------------------------------------
* IOSXE
    * Modified ShowBgpDetailSuperParser:
        * Tightened p17 regex to match only Local or valid BGP AS-Path tokens and allow wildcard (*) and underscore characters in imported path strings, preventing echoed commands and Updated on timestamps from polluting route_info.
        * Reset per-path route_info, route_status, imported_path_from, imported_safety_path, aggregated_by_as, aggregated_by_address, and refresh_epoch state between paths and prefixes to prevent stale cross-path leakage.
