--------------------------------------------------------------------------------
                            Fix
--------------------------------------------------------------------------------
* IOSXE
    * Modified ShowVlanBrief:
        * Accept colons in vlan_name in patterns p1 and p2 for rows with or without ports.
        * Keep comma-separated ports distinct even when the CLI omits spaces after commas.
