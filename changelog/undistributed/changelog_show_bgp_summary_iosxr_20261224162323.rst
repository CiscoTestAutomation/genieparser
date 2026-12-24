--------------------------------------------------------------------------------
                            Fix
--------------------------------------------------------------------------------
* IOSXR
    * Modified ShowBgpSummary:
        * Updated ShowBgpInstanceSummary (p2, p3, p4, p5, p6) to initialize nested instance/vrf/address_family dicts with setdefault, fixing KeyError: 'instance' and KeyError: 'address_family' when parsing 'show bgp all all summary' via ShowBgpSummary.
        * Updated regex pattern p13 in ShowBgpInstanceSummary to match multi-word NSR initial initsync statuses such as '(Not Reached)'.
        * Deferred neighbor dictionary creation from p17_1 to p17_2 in ShowBgpInstanceSummary and restricted p17_1 to IP-like tokens to avoid KeyError or empty neighbor entries.
        * Updated ShowBgpSummary and ShowBgpL2vpnEvpnSummary to check 'if output is None:' instead of ignoring or short-circuiting empty output strings.
