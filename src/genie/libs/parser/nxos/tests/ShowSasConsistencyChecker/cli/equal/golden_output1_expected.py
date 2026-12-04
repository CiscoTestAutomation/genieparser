expected_output = {
    "checks": [
        {
            "status": "SUCCESS",
            "message": "Firewall admin state is in-service.",
            "section": "SERVICE-ACCELERATION CONFIG CONSISTENCY",
            "scope": "vxlan-1001",
        },
        {
            "status": "SUCCESS",
            "message": "VRF 'vxlan-1001' is configured with dynamic module "
            "affinity (0)",
            "section": "SERVICE-ACCELERATION CONFIG CONSISTENCY",
            "scope": "vxlan-1001",
        },
        {
            "status": "SUCCESS",
            "message": "Module affinity matches for VRF 'vxlan-1001' - "
            "Configured: 0, Programmed: 1-2",
            "section": "SERVICE-ACCELERATION CONFIG CONSISTENCY",
            "scope": "vxlan-1001",
        },
        {
            "status": "SUCCESS",
            "message": "VRF 'vxlan-1001' operational state 'forwarding "
            "ready' is consistent with admin state 'in-service'",
            "section": "SAS OPERATIONAL CONSISTENCY",
            "scope": "vxlan-1001",
        },
        {
            "status": "SUCCESS",
            "message": "Interface Service-Port-Channel512.25 state check "
            "passed",
            "section": "SAS REDIRECT CONSISTENCY",
            "scope": "vxlan-1001",
        },
        {
            "status": "SUCCESS",
            "message": "Pass-1 ACLs in VRF vxlan-1001 have consistent "
            "redirect ports: SPo512.25",
            "section": "SAS REDIRECT CONSISTENCY",
            "scope": "vxlan-1001",
        },
        {
            "status": "SUCCESS",
            "message": "Pass-2 ACLs in VRF vxlan-1001 have consistent "
            "redirect ports: SPo512.25",
            "section": "SAS REDIRECT CONSISTENCY",
            "scope": "vxlan-1001",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: Interface Vlan11 has 2 redirect rule(s) for "
            "VRF vxlan-1001",
            "section": "SAS REDIRECT CONSISTENCY",
            "scope": "vxlan-1001",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: Interface Vlan11 has 2 redirect rule(s) for "
            "VRF vxlan-1001",
            "section": "SAS REDIRECT CONSISTENCY",
            "scope": "vxlan-1001",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L3 Policy "
            "Pass-1(__epbr_ip_dpu_inside) on interface Vlan11 in "
            "VRF vxlan-1001 has valid Redirect interface "
            "SPo512.25 in HW",
            "section": "SAS REDIRECT CONSISTENCY",
            "scope": "vxlan-1001",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L3 Policy "
            "Pass-1(__epbr_ipv6_dpu_inside) on interface Vlan11 "
            "in VRF vxlan-1001 has valid Redirect interface "
            "SPo512.25 in HW",
            "section": "SAS REDIRECT CONSISTENCY",
            "scope": "vxlan-1001",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: Interface Vlan12 has 2 redirect rule(s) for "
            "VRF vxlan-1001",
            "section": "SAS REDIRECT CONSISTENCY",
            "scope": "vxlan-1001",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: Interface Vlan12 has 2 redirect rule(s) for "
            "VRF vxlan-1001",
            "section": "SAS REDIRECT CONSISTENCY",
            "scope": "vxlan-1001",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L3 Policy "
            "Pass-1(__epbr_ip_dpu_inside) on interface Vlan12 in "
            "VRF vxlan-1001 has valid Redirect interface "
            "SPo512.25 in HW",
            "section": "SAS REDIRECT CONSISTENCY",
            "scope": "vxlan-1001",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L3 Policy "
            "Pass-1(__epbr_ipv6_dpu_inside) on interface Vlan12 "
            "in VRF vxlan-1001 has valid Redirect interface "
            "SPo512.25 in HW",
            "section": "SAS REDIRECT CONSISTENCY",
            "scope": "vxlan-1001",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: Interface Vlan13 has 2 redirect rule(s) for "
            "VRF vxlan-1001",
            "section": "SAS REDIRECT CONSISTENCY",
            "scope": "vxlan-1001",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: Interface Vlan13 has 2 redirect rule(s) for "
            "VRF vxlan-1001",
            "section": "SAS REDIRECT CONSISTENCY",
            "scope": "vxlan-1001",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L3 Policy "
            "Pass-1(__epbr_ip_dpu_inside) on interface Vlan13 in "
            "VRF vxlan-1001 has valid Redirect interface "
            "SPo512.25 in HW",
            "section": "SAS REDIRECT CONSISTENCY",
            "scope": "vxlan-1001",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L3 Policy "
            "Pass-1(__epbr_ipv6_dpu_inside) on interface Vlan13 "
            "in VRF vxlan-1001 has valid Redirect interface "
            "SPo512.25 in HW",
            "section": "SAS REDIRECT CONSISTENCY",
            "scope": "vxlan-1001",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: Interface Vlan14 has 2 redirect rule(s) for "
            "VRF vxlan-1001",
            "section": "SAS REDIRECT CONSISTENCY",
            "scope": "vxlan-1001",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: Interface Vlan14 has 2 redirect rule(s) for "
            "VRF vxlan-1001",
            "section": "SAS REDIRECT CONSISTENCY",
            "scope": "vxlan-1001",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L3 Policy "
            "Pass-1(__epbr_ip_dpu_inside) on interface Vlan14 in "
            "VRF vxlan-1001 has valid Redirect interface "
            "SPo512.25 in HW",
            "section": "SAS REDIRECT CONSISTENCY",
            "scope": "vxlan-1001",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L3 Policy "
            "Pass-1(__epbr_ipv6_dpu_inside) on interface Vlan14 "
            "in VRF vxlan-1001 has valid Redirect interface "
            "SPo512.25 in HW",
            "section": "SAS REDIRECT CONSISTENCY",
            "scope": "vxlan-1001",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: Interface Vlan15 has 2 redirect rule(s) for "
            "VRF vxlan-1001",
            "section": "SAS REDIRECT CONSISTENCY",
            "scope": "vxlan-1001",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: Interface Vlan15 has 2 redirect rule(s) for "
            "VRF vxlan-1001",
            "section": "SAS REDIRECT CONSISTENCY",
            "scope": "vxlan-1001",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L3 Policy "
            "Pass-1(__epbr_ip_dpu_inside) on interface Vlan15 in "
            "VRF vxlan-1001 has valid Redirect interface "
            "SPo512.25 in HW",
            "section": "SAS REDIRECT CONSISTENCY",
            "scope": "vxlan-1001",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L3 Policy "
            "Pass-1(__epbr_ipv6_dpu_inside) on interface Vlan15 "
            "in VRF vxlan-1001 has valid Redirect interface "
            "SPo512.25 in HW",
            "section": "SAS REDIRECT CONSISTENCY",
            "scope": "vxlan-1001",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: Interface port-channel122.1 has 2 redirect "
            "rule(s) for VRF vxlan-1001",
            "section": "SAS REDIRECT CONSISTENCY",
            "scope": "vxlan-1001",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: Interface port-channel122.1 has 2 redirect "
            "rule(s) for VRF vxlan-1001",
            "section": "SAS REDIRECT CONSISTENCY",
            "scope": "vxlan-1001",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L3 Policy "
            "Pass-1(__epbr_ip_dpu_inside) on interface "
            "port-channel122.1 in VRF vxlan-1001 has valid "
            "Redirect interface SPo512.25 in HW",
            "section": "SAS REDIRECT CONSISTENCY",
            "scope": "vxlan-1001",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L3 Policy "
            "Pass-1(__epbr_ipv6_dpu_inside) on interface "
            "port-channel122.1 in VRF vxlan-1001 has valid "
            "Redirect interface SPo512.25 in HW",
            "section": "SAS REDIRECT CONSISTENCY",
            "scope": "vxlan-1001",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: Interface Ethernet1/53/1.1 has 2 redirect "
            "rule(s) for VRF vxlan-1001",
            "section": "SAS REDIRECT CONSISTENCY",
            "scope": "vxlan-1001",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: Interface Ethernet1/53/1.1 has 2 redirect "
            "rule(s) for VRF vxlan-1001",
            "section": "SAS REDIRECT CONSISTENCY",
            "scope": "vxlan-1001",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L3 Policy "
            "Pass-1(__epbr_ip_dpu_inside) on interface "
            "Ethernet1/53/1.1 in VRF vxlan-1001 has valid "
            "Redirect interface SPo512.25 in HW",
            "section": "SAS REDIRECT CONSISTENCY",
            "scope": "vxlan-1001",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L3 Policy "
            "Pass-1(__epbr_ipv6_dpu_inside) on interface "
            "Ethernet1/53/1.1 in VRF vxlan-1001 has valid "
            "Redirect interface SPo512.25 in HW",
            "section": "SAS REDIRECT CONSISTENCY",
            "scope": "vxlan-1001",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: Found Pass-1 redirect rules on 7 interface(s) "
            "for VRF vxlan-1001",
            "section": "SAS REDIRECT CONSISTENCY",
            "scope": "vxlan-1001",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: Interface Service-Port-Channel512 has 4 "
            "redirect rule(s) for VRF vxlan-1001",
            "section": "SAS REDIRECT CONSISTENCY",
            "scope": "vxlan-1001",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L3 Policy "
            "Pass-2(__epbr_ip_dpu_post_fwd) on interface "
            "Service-Port-Channel512 in VRF vxlan-1001 has valid "
            "Redirect interface SPo512.25 in HW",
            "section": "SAS REDIRECT CONSISTENCY",
            "scope": "vxlan-1001",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L3 Policy "
            "Pass-2(__epbr_ip_dpu_post_fwd) on interface "
            "Service-Port-Channel512 in VRF vxlan-1001 has valid "
            "Redirect interface SPo512.25 in HW",
            "section": "SAS REDIRECT CONSISTENCY",
            "scope": "vxlan-1001",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L3 Policy "
            "Pass-2(__epbr_ipv6_dpu_post_fwd) on interface "
            "Service-Port-Channel512 in VRF vxlan-1001 has valid "
            "Redirect interface SPo512.25 in HW",
            "section": "SAS REDIRECT CONSISTENCY",
            "scope": "vxlan-1001",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L3 Policy "
            "Pass-2(__epbr_ipv6_dpu_post_fwd) on interface "
            "Service-Port-Channel512 in VRF vxlan-1001 has valid "
            "Redirect interface SPo512.25 in HW",
            "section": "SAS REDIRECT CONSISTENCY",
            "scope": "vxlan-1001",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: Found Pass-2 redirect rules on 1 interface(s) "
            "for VRF vxlan-1001",
            "section": "SAS REDIRECT CONSISTENCY",
            "scope": "vxlan-1001",
        },
        {
            "status": "SUCCESS",
            "message": "All data-plane interfaces for vrf vxlan-1001 are "
            "present in configured interfaces of Pass-1 ACL "
            "'__epbr_ip_dpu_inside'",
            "section": "POLICY ENFORCEMENT CONSISTENCY",
            "scope": "vxlan-1001",
        },
        {
            "status": "SUCCESS",
            "message": "All data-plane interfaces for vrf vxlan-1001 are "
            "present in active interfaces for Pass-1 ACL "
            "'__epbr_ip_dpu_inside'",
            "section": "POLICY ENFORCEMENT CONSISTENCY",
            "scope": "vxlan-1001",
        },
        {
            "status": "SUCCESS",
            "message": "All data-plane interfaces for vrf vxlan-1001 are "
            "present in configured interfaces of Pass-1 ACL "
            "'__epbr_ipv6_dpu_inside'",
            "section": "POLICY ENFORCEMENT CONSISTENCY",
            "scope": "vxlan-1001",
        },
        {
            "status": "SUCCESS",
            "message": "All data-plane interfaces for vrf vxlan-1001 are "
            "present in active interfaces for Pass-1 ACL "
            "'__epbr_ipv6_dpu_inside'",
            "section": "POLICY ENFORCEMENT CONSISTENCY",
            "scope": "vxlan-1001",
        },
    ]
}
