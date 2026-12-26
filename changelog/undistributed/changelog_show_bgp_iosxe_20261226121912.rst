--------------------------------------------------------------------------------
                            Fix
--------------------------------------------------------------------------------
* IOSXE
    * Modified ShowBgpNeighborsAdvertisedRoutesSuperParser:
        * Skip the neighbor lookup when the caller supplies a VRF so saved advertised routes can be parsed offline.
    * Modified ShowIpBgpNeighborsAdvertisedRoutes:
        * Forward the supplied VRF to the advertised routes parser.
