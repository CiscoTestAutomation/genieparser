--------------------------------------------------------------------------------
                            Fix
--------------------------------------------------------------------------------
* IOSXE
    * Modified ShowEnvironmentPowerAll:
        * Updated regex pattern <p1> to accept a multi-word status and Unknown watts, so a power supply with no input power is no longer dropped.
