--------------------------------------------------------------------------------
                            Fix
--------------------------------------------------------------------------------
* IOSXE
    * Modified ShowSwitchStackPortsSummary:
        * Updated regex pattern <p1> to accept ports that are down, "No cable" and the "neighbor/port" format.
        * Changed <neighbor> from schema to Optional and added Optional <neighbor_port>.
    * Modified ShowStackPower:
        * Corrected cli_command, which held two commands in one string, so 'show stack-power' is found.
