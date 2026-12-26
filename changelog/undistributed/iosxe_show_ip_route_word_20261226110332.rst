--------------------------------------------------------------------------------
                            Fix
--------------------------------------------------------------------------------
* IOSXE
    * Modified ShowIpRouteWord:
        * Updated p5 to capture nexthop and interface when a routing descriptor
          specifies a via interface without a preceding from address and age.
