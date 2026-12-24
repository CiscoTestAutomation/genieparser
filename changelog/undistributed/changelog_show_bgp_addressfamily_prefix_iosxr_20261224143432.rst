--------------------------------------------------------------------------------
                            Fix
--------------------------------------------------------------------------------
* IOSXR
    * Modified ShowBgpAddressfamilyPrefix:
        * Updated regex pattern p7 to parse multi-hop AS-Paths (including AS_SET/AS_CONFED/4-byte ASDOT) and trailing parenthesized route status suffixes such as '(Received from a RR-client)', storing the normalized suffix in Optional('route_status').
        * Added p5_1 advertised-block indentation handling and per-path state resets in p6 to prevent update-group IDs or peer IPs from being parsed as AS-Paths.
        * Added p11_1 and Optional('community') (ListOf(str)) to parse standard BGP Community lines, and added missing Optional('extended_community') to ShowBgpAddressfamilyPrefixSchema.
        * Changed origin_metric and localpref to Optional in ShowBgpAddressfamilyPrefixSchema, and updated p9 with Optional('multipath') support.
