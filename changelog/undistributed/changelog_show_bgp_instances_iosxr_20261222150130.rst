--------------------------------------------------------------------------------
                            Fix
--------------------------------------------------------------------------------
* IOSXR
    * Modified ShowBgpInstances:
        * Changed 'instance' key in ShowBgpInstancesSchema to Optional to support 'show bgp instances' outputs with zero configured BGP instances ('Number of BGP instances: 0').
