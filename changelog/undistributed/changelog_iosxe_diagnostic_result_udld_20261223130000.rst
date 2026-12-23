--------------------------------------------------------------------------------
                            New
--------------------------------------------------------------------------------
* IOSXE
    * Added ShowDiagnosticResultSwitch:
        * show diagnostic result switch {switch_number}

--------------------------------------------------------------------------------
                            Fix
--------------------------------------------------------------------------------
* IOSXE
    * Modified ShowUdldNeighbor:
        * Changed <interfaces> from schema to Optional, so output with no neighbors is parsed.
