expected_output = {
    "checks": [
        {
            "status": "SUCCESS",
            "message": "Firewall admin state is in-service.",
            "section": "SERVICE-ACCELERATION CONFIG CONSISTENCY",
            "scope": "2001",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2001' is configured with dynamic module "
            "affinity (0)",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2001",
        },
        {
            "status": "SUCCESS",
            "message": "Module affinity matches for VLAN '2001' - "
            "Configured: 0, Programmed: 1-2",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2001",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2001' operational state 'forwarding ready' is "
            "consistent with admin state 'in-service'",
            "section": "SAS OPERATIONAL CONSISTENCY",
            "scope": "2001",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN access map "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2001'",
            "section": "SAS VLAN ACCESS MAP CONSISTENCY",
            "scope": "2001",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN filter "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2001'",
            "section": "SAS VLAN FILTER CONSISTENCY",
            "scope": "2001",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: Vlan 2001 has 2 redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2001",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-1(__epbr_dpu_inside___dpu_all_dpu_vlan_redir) "
            "on vlan 2001 has valid Redirect interface "
            "Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2001",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ip_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2001",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ipv6_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2001",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: L2 Pass 2 ACL (Service-Port-Channel512) has 2 "
            "redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2001",
        },
        {
            "status": "SUCCESS",
            "message": "Firewall admin state is in-service.",
            "section": "SERVICE-ACCELERATION CONFIG CONSISTENCY",
            "scope": "2002",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2002' is configured with dynamic module "
            "affinity (0)",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2002",
        },
        {
            "status": "SUCCESS",
            "message": "Module affinity matches for VLAN '2002' - "
            "Configured: 0, Programmed: 1-2",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2002",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2002' operational state 'forwarding ready' is "
            "consistent with admin state 'in-service'",
            "section": "SAS OPERATIONAL CONSISTENCY",
            "scope": "2002",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN access map "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2002'",
            "section": "SAS VLAN ACCESS MAP CONSISTENCY",
            "scope": "2002",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN filter "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2002'",
            "section": "SAS VLAN FILTER CONSISTENCY",
            "scope": "2002",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: Vlan 2002 has 2 redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2002",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-1(__epbr_dpu_inside___dpu_all_dpu_vlan_redir) "
            "on vlan 2002 has valid Redirect interface "
            "Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2002",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ip_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2002",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ipv6_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2002",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: L2 Pass 2 ACL (Service-Port-Channel512) has 2 "
            "redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2002",
        },
        {
            "status": "SUCCESS",
            "message": "Firewall admin state is in-service.",
            "section": "SERVICE-ACCELERATION CONFIG CONSISTENCY",
            "scope": "2003",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2003' is configured with dynamic module "
            "affinity (0)",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2003",
        },
        {
            "status": "SUCCESS",
            "message": "Module affinity matches for VLAN '2003' - "
            "Configured: 0, Programmed: 1-2",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2003",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2003' operational state 'forwarding ready' is "
            "consistent with admin state 'in-service'",
            "section": "SAS OPERATIONAL CONSISTENCY",
            "scope": "2003",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN access map "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2003'",
            "section": "SAS VLAN ACCESS MAP CONSISTENCY",
            "scope": "2003",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN filter "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2003'",
            "section": "SAS VLAN FILTER CONSISTENCY",
            "scope": "2003",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: Vlan 2003 has 2 redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2003",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-1(__epbr_dpu_inside___dpu_all_dpu_vlan_redir) "
            "on vlan 2003 has valid Redirect interface "
            "Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2003",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ip_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2003",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ipv6_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2003",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: L2 Pass 2 ACL (Service-Port-Channel512) has 2 "
            "redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2003",
        },
        {
            "status": "SUCCESS",
            "message": "Firewall admin state is in-service.",
            "section": "SERVICE-ACCELERATION CONFIG CONSISTENCY",
            "scope": "2004",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2004' is configured with dynamic module "
            "affinity (0)",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2004",
        },
        {
            "status": "SUCCESS",
            "message": "Module affinity matches for VLAN '2004' - "
            "Configured: 0, Programmed: 1-2",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2004",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2004' operational state 'forwarding ready' is "
            "consistent with admin state 'in-service'",
            "section": "SAS OPERATIONAL CONSISTENCY",
            "scope": "2004",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN access map "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2004'",
            "section": "SAS VLAN ACCESS MAP CONSISTENCY",
            "scope": "2004",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN filter "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2004'",
            "section": "SAS VLAN FILTER CONSISTENCY",
            "scope": "2004",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: Vlan 2004 has 2 redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2004",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-1(__epbr_dpu_inside___dpu_all_dpu_vlan_redir) "
            "on vlan 2004 has valid Redirect interface "
            "Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2004",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ip_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2004",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ipv6_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2004",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: L2 Pass 2 ACL (Service-Port-Channel512) has 2 "
            "redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2004",
        },
        {
            "status": "SUCCESS",
            "message": "Firewall admin state is in-service.",
            "section": "SERVICE-ACCELERATION CONFIG CONSISTENCY",
            "scope": "2005",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2005' is configured with dynamic module "
            "affinity (0)",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2005",
        },
        {
            "status": "SUCCESS",
            "message": "Module affinity matches for VLAN '2005' - "
            "Configured: 0, Programmed: 1-2",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2005",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2005' operational state 'forwarding ready' is "
            "consistent with admin state 'in-service'",
            "section": "SAS OPERATIONAL CONSISTENCY",
            "scope": "2005",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN access map "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2005'",
            "section": "SAS VLAN ACCESS MAP CONSISTENCY",
            "scope": "2005",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN filter "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2005'",
            "section": "SAS VLAN FILTER CONSISTENCY",
            "scope": "2005",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: Vlan 2005 has 2 redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2005",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-1(__epbr_dpu_inside___dpu_all_dpu_vlan_redir) "
            "on vlan 2005 has valid Redirect interface "
            "Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2005",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ip_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2005",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ipv6_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2005",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: L2 Pass 2 ACL (Service-Port-Channel512) has 2 "
            "redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2005",
        },
        {
            "status": "SUCCESS",
            "message": "Firewall admin state is in-service.",
            "section": "SERVICE-ACCELERATION CONFIG CONSISTENCY",
            "scope": "2006",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2006' is configured with dynamic module "
            "affinity (0)",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2006",
        },
        {
            "status": "SUCCESS",
            "message": "Module affinity matches for VLAN '2006' - "
            "Configured: 0, Programmed: 1-2",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2006",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2006' operational state 'forwarding ready' is "
            "consistent with admin state 'in-service'",
            "section": "SAS OPERATIONAL CONSISTENCY",
            "scope": "2006",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN access map "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2006'",
            "section": "SAS VLAN ACCESS MAP CONSISTENCY",
            "scope": "2006",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN filter "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2006'",
            "section": "SAS VLAN FILTER CONSISTENCY",
            "scope": "2006",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: Vlan 2006 has 2 redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2006",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-1(__epbr_dpu_inside___dpu_all_dpu_vlan_redir) "
            "on vlan 2006 has valid Redirect interface "
            "Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2006",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ip_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2006",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ipv6_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2006",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: L2 Pass 2 ACL (Service-Port-Channel512) has 2 "
            "redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2006",
        },
        {
            "status": "SUCCESS",
            "message": "Firewall admin state is in-service.",
            "section": "SERVICE-ACCELERATION CONFIG CONSISTENCY",
            "scope": "2007",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2007' is configured with dynamic module "
            "affinity (0)",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2007",
        },
        {
            "status": "SUCCESS",
            "message": "Module affinity matches for VLAN '2007' - "
            "Configured: 0, Programmed: 1-2",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2007",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2007' operational state 'forwarding ready' is "
            "consistent with admin state 'in-service'",
            "section": "SAS OPERATIONAL CONSISTENCY",
            "scope": "2007",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN access map "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2007'",
            "section": "SAS VLAN ACCESS MAP CONSISTENCY",
            "scope": "2007",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN filter "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2007'",
            "section": "SAS VLAN FILTER CONSISTENCY",
            "scope": "2007",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: Vlan 2007 has 2 redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2007",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-1(__epbr_dpu_inside___dpu_all_dpu_vlan_redir) "
            "on vlan 2007 has valid Redirect interface "
            "Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2007",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ip_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2007",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ipv6_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2007",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: L2 Pass 2 ACL (Service-Port-Channel512) has 2 "
            "redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2007",
        },
        {
            "status": "SUCCESS",
            "message": "Firewall admin state is in-service.",
            "section": "SERVICE-ACCELERATION CONFIG CONSISTENCY",
            "scope": "2008",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2008' is configured with dynamic module "
            "affinity (0)",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2008",
        },
        {
            "status": "SUCCESS",
            "message": "Module affinity matches for VLAN '2008' - "
            "Configured: 0, Programmed: 1-2",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2008",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2008' operational state 'forwarding ready' is "
            "consistent with admin state 'in-service'",
            "section": "SAS OPERATIONAL CONSISTENCY",
            "scope": "2008",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN access map "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2008'",
            "section": "SAS VLAN ACCESS MAP CONSISTENCY",
            "scope": "2008",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN filter "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2008'",
            "section": "SAS VLAN FILTER CONSISTENCY",
            "scope": "2008",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: Vlan 2008 has 2 redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2008",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-1(__epbr_dpu_inside___dpu_all_dpu_vlan_redir) "
            "on vlan 2008 has valid Redirect interface "
            "Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2008",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ip_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2008",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ipv6_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2008",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: L2 Pass 2 ACL (Service-Port-Channel512) has 2 "
            "redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2008",
        },
        {
            "status": "SUCCESS",
            "message": "Firewall admin state is in-service.",
            "section": "SERVICE-ACCELERATION CONFIG CONSISTENCY",
            "scope": "2009",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2009' is configured with dynamic module "
            "affinity (0)",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2009",
        },
        {
            "status": "SUCCESS",
            "message": "Module affinity matches for VLAN '2009' - "
            "Configured: 0, Programmed: 1-2",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2009",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2009' operational state 'forwarding ready' is "
            "consistent with admin state 'in-service'",
            "section": "SAS OPERATIONAL CONSISTENCY",
            "scope": "2009",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN access map "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2009'",
            "section": "SAS VLAN ACCESS MAP CONSISTENCY",
            "scope": "2009",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN filter "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2009'",
            "section": "SAS VLAN FILTER CONSISTENCY",
            "scope": "2009",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: Vlan 2009 has 2 redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2009",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-1(__epbr_dpu_inside___dpu_all_dpu_vlan_redir) "
            "on vlan 2009 has valid Redirect interface "
            "Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2009",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ip_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2009",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ipv6_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2009",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: L2 Pass 2 ACL (Service-Port-Channel512) has 2 "
            "redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2009",
        },
        {
            "status": "SUCCESS",
            "message": "Firewall admin state is in-service.",
            "section": "SERVICE-ACCELERATION CONFIG CONSISTENCY",
            "scope": "2010",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2010' is configured with dynamic module "
            "affinity (0)",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2010",
        },
        {
            "status": "SUCCESS",
            "message": "Module affinity matches for VLAN '2010' - "
            "Configured: 0, Programmed: 1-2",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2010",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2010' operational state 'forwarding ready' is "
            "consistent with admin state 'in-service'",
            "section": "SAS OPERATIONAL CONSISTENCY",
            "scope": "2010",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN access map "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2010'",
            "section": "SAS VLAN ACCESS MAP CONSISTENCY",
            "scope": "2010",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN filter "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2010'",
            "section": "SAS VLAN FILTER CONSISTENCY",
            "scope": "2010",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: Vlan 2010 has 2 redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2010",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-1(__epbr_dpu_inside___dpu_all_dpu_vlan_redir) "
            "on vlan 2010 has valid Redirect interface "
            "Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2010",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ip_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2010",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ipv6_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2010",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: L2 Pass 2 ACL (Service-Port-Channel512) has 2 "
            "redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2010",
        },
        {
            "status": "SUCCESS",
            "message": "Firewall admin state is in-service.",
            "section": "SERVICE-ACCELERATION CONFIG CONSISTENCY",
            "scope": "2011",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2011' is configured with dynamic module "
            "affinity (0)",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2011",
        },
        {
            "status": "SUCCESS",
            "message": "Module affinity matches for VLAN '2011' - "
            "Configured: 0, Programmed: 1-2",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2011",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2011' operational state 'forwarding ready' is "
            "consistent with admin state 'in-service'",
            "section": "SAS OPERATIONAL CONSISTENCY",
            "scope": "2011",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN access map "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2011'",
            "section": "SAS VLAN ACCESS MAP CONSISTENCY",
            "scope": "2011",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN filter "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2011'",
            "section": "SAS VLAN FILTER CONSISTENCY",
            "scope": "2011",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: Vlan 2011 has 2 redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2011",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-1(__epbr_dpu_inside___dpu_all_dpu_vlan_redir) "
            "on vlan 2011 has valid Redirect interface "
            "Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2011",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ip_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2011",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ipv6_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2011",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: L2 Pass 2 ACL (Service-Port-Channel512) has 2 "
            "redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2011",
        },
        {
            "status": "SUCCESS",
            "message": "Firewall admin state is in-service.",
            "section": "SERVICE-ACCELERATION CONFIG CONSISTENCY",
            "scope": "2012",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2012' is configured with dynamic module "
            "affinity (0)",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2012",
        },
        {
            "status": "SUCCESS",
            "message": "Module affinity matches for VLAN '2012' - "
            "Configured: 0, Programmed: 1-2",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2012",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2012' operational state 'forwarding ready' is "
            "consistent with admin state 'in-service'",
            "section": "SAS OPERATIONAL CONSISTENCY",
            "scope": "2012",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN access map "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2012'",
            "section": "SAS VLAN ACCESS MAP CONSISTENCY",
            "scope": "2012",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN filter "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2012'",
            "section": "SAS VLAN FILTER CONSISTENCY",
            "scope": "2012",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: Vlan 2012 has 2 redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2012",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-1(__epbr_dpu_inside___dpu_all_dpu_vlan_redir) "
            "on vlan 2012 has valid Redirect interface "
            "Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2012",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ip_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2012",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ipv6_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2012",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: L2 Pass 2 ACL (Service-Port-Channel512) has 2 "
            "redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2012",
        },
        {
            "status": "SUCCESS",
            "message": "Firewall admin state is in-service.",
            "section": "SERVICE-ACCELERATION CONFIG CONSISTENCY",
            "scope": "2013",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2013' is configured with dynamic module "
            "affinity (0)",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2013",
        },
        {
            "status": "SUCCESS",
            "message": "Module affinity matches for VLAN '2013' - "
            "Configured: 0, Programmed: 1-2",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2013",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2013' operational state 'forwarding ready' is "
            "consistent with admin state 'in-service'",
            "section": "SAS OPERATIONAL CONSISTENCY",
            "scope": "2013",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN access map "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2013'",
            "section": "SAS VLAN ACCESS MAP CONSISTENCY",
            "scope": "2013",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN filter "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2013'",
            "section": "SAS VLAN FILTER CONSISTENCY",
            "scope": "2013",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: Vlan 2013 has 2 redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2013",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-1(__epbr_dpu_inside___dpu_all_dpu_vlan_redir) "
            "on vlan 2013 has valid Redirect interface "
            "Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2013",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ip_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2013",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ipv6_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2013",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: L2 Pass 2 ACL (Service-Port-Channel512) has 2 "
            "redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2013",
        },
        {
            "status": "SUCCESS",
            "message": "Firewall admin state is in-service.",
            "section": "SERVICE-ACCELERATION CONFIG CONSISTENCY",
            "scope": "2014",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2014' is configured with dynamic module "
            "affinity (0)",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2014",
        },
        {
            "status": "SUCCESS",
            "message": "Module affinity matches for VLAN '2014' - "
            "Configured: 0, Programmed: 1-2",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2014",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2014' operational state 'forwarding ready' is "
            "consistent with admin state 'in-service'",
            "section": "SAS OPERATIONAL CONSISTENCY",
            "scope": "2014",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN access map "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2014'",
            "section": "SAS VLAN ACCESS MAP CONSISTENCY",
            "scope": "2014",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN filter "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2014'",
            "section": "SAS VLAN FILTER CONSISTENCY",
            "scope": "2014",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: Vlan 2014 has 2 redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2014",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-1(__epbr_dpu_inside___dpu_all_dpu_vlan_redir) "
            "on vlan 2014 has valid Redirect interface "
            "Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2014",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ip_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2014",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ipv6_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2014",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: L2 Pass 2 ACL (Service-Port-Channel512) has 2 "
            "redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2014",
        },
        {
            "status": "SUCCESS",
            "message": "Firewall admin state is in-service.",
            "section": "SERVICE-ACCELERATION CONFIG CONSISTENCY",
            "scope": "2015",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2015' is configured with dynamic module "
            "affinity (0)",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2015",
        },
        {
            "status": "SUCCESS",
            "message": "Module affinity matches for VLAN '2015' - "
            "Configured: 0, Programmed: 1-2",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2015",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2015' operational state 'forwarding ready' is "
            "consistent with admin state 'in-service'",
            "section": "SAS OPERATIONAL CONSISTENCY",
            "scope": "2015",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN access map "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2015'",
            "section": "SAS VLAN ACCESS MAP CONSISTENCY",
            "scope": "2015",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN filter "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2015'",
            "section": "SAS VLAN FILTER CONSISTENCY",
            "scope": "2015",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: Vlan 2015 has 2 redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2015",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-1(__epbr_dpu_inside___dpu_all_dpu_vlan_redir) "
            "on vlan 2015 has valid Redirect interface "
            "Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2015",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ip_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2015",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ipv6_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2015",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: L2 Pass 2 ACL (Service-Port-Channel512) has 2 "
            "redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2015",
        },
        {
            "status": "SUCCESS",
            "message": "Firewall admin state is in-service.",
            "section": "SERVICE-ACCELERATION CONFIG CONSISTENCY",
            "scope": "2016",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2016' is configured with dynamic module "
            "affinity (0)",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2016",
        },
        {
            "status": "SUCCESS",
            "message": "Module affinity matches for VLAN '2016' - "
            "Configured: 0, Programmed: 1-2",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2016",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2016' operational state 'forwarding ready' is "
            "consistent with admin state 'in-service'",
            "section": "SAS OPERATIONAL CONSISTENCY",
            "scope": "2016",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN access map "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2016'",
            "section": "SAS VLAN ACCESS MAP CONSISTENCY",
            "scope": "2016",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN filter "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2016'",
            "section": "SAS VLAN FILTER CONSISTENCY",
            "scope": "2016",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: Vlan 2016 has 2 redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2016",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-1(__epbr_dpu_inside___dpu_all_dpu_vlan_redir) "
            "on vlan 2016 has valid Redirect interface "
            "Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2016",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ip_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2016",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ipv6_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2016",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: L2 Pass 2 ACL (Service-Port-Channel512) has 2 "
            "redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2016",
        },
        {
            "status": "SUCCESS",
            "message": "Firewall admin state is in-service.",
            "section": "SERVICE-ACCELERATION CONFIG CONSISTENCY",
            "scope": "2017",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2017' is configured with dynamic module "
            "affinity (0)",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2017",
        },
        {
            "status": "SUCCESS",
            "message": "Module affinity matches for VLAN '2017' - "
            "Configured: 0, Programmed: 1-2",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2017",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2017' operational state 'forwarding ready' is "
            "consistent with admin state 'in-service'",
            "section": "SAS OPERATIONAL CONSISTENCY",
            "scope": "2017",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN access map "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2017'",
            "section": "SAS VLAN ACCESS MAP CONSISTENCY",
            "scope": "2017",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN filter "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2017'",
            "section": "SAS VLAN FILTER CONSISTENCY",
            "scope": "2017",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: Vlan 2017 has 2 redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2017",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-1(__epbr_dpu_inside___dpu_all_dpu_vlan_redir) "
            "on vlan 2017 has valid Redirect interface "
            "Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2017",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ip_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2017",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ipv6_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2017",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: L2 Pass 2 ACL (Service-Port-Channel512) has 2 "
            "redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2017",
        },
        {
            "status": "SUCCESS",
            "message": "Firewall admin state is in-service.",
            "section": "SERVICE-ACCELERATION CONFIG CONSISTENCY",
            "scope": "2018",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2018' is configured with dynamic module "
            "affinity (0)",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2018",
        },
        {
            "status": "SUCCESS",
            "message": "Module affinity matches for VLAN '2018' - "
            "Configured: 0, Programmed: 1-2",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2018",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2018' operational state 'forwarding ready' is "
            "consistent with admin state 'in-service'",
            "section": "SAS OPERATIONAL CONSISTENCY",
            "scope": "2018",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN access map "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2018'",
            "section": "SAS VLAN ACCESS MAP CONSISTENCY",
            "scope": "2018",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN filter "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2018'",
            "section": "SAS VLAN FILTER CONSISTENCY",
            "scope": "2018",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: Vlan 2018 has 2 redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2018",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-1(__epbr_dpu_inside___dpu_all_dpu_vlan_redir) "
            "on vlan 2018 has valid Redirect interface "
            "Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2018",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ip_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2018",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ipv6_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2018",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: L2 Pass 2 ACL (Service-Port-Channel512) has 2 "
            "redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2018",
        },
        {
            "status": "SUCCESS",
            "message": "Firewall admin state is in-service.",
            "section": "SERVICE-ACCELERATION CONFIG CONSISTENCY",
            "scope": "2019",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2019' is configured with dynamic module "
            "affinity (0)",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2019",
        },
        {
            "status": "SUCCESS",
            "message": "Module affinity matches for VLAN '2019' - "
            "Configured: 0, Programmed: 1-2",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2019",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2019' operational state 'forwarding ready' is "
            "consistent with admin state 'in-service'",
            "section": "SAS OPERATIONAL CONSISTENCY",
            "scope": "2019",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN access map "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2019'",
            "section": "SAS VLAN ACCESS MAP CONSISTENCY",
            "scope": "2019",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN filter "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2019'",
            "section": "SAS VLAN FILTER CONSISTENCY",
            "scope": "2019",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: Vlan 2019 has 2 redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2019",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-1(__epbr_dpu_inside___dpu_all_dpu_vlan_redir) "
            "on vlan 2019 has valid Redirect interface "
            "Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2019",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ip_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2019",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ipv6_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2019",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: L2 Pass 2 ACL (Service-Port-Channel512) has 2 "
            "redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2019",
        },
        {
            "status": "SUCCESS",
            "message": "Firewall admin state is in-service.",
            "section": "SERVICE-ACCELERATION CONFIG CONSISTENCY",
            "scope": "2020",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2020' is configured with dynamic module "
            "affinity (0)",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2020",
        },
        {
            "status": "SUCCESS",
            "message": "Module affinity matches for VLAN '2020' - "
            "Configured: 0, Programmed: 1-2",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2020",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2020' operational state 'forwarding ready' is "
            "consistent with admin state 'in-service'",
            "section": "SAS OPERATIONAL CONSISTENCY",
            "scope": "2020",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN access map "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2020'",
            "section": "SAS VLAN ACCESS MAP CONSISTENCY",
            "scope": "2020",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN filter "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2020'",
            "section": "SAS VLAN FILTER CONSISTENCY",
            "scope": "2020",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: Vlan 2020 has 2 redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2020",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-1(__epbr_dpu_inside___dpu_all_dpu_vlan_redir) "
            "on vlan 2020 has valid Redirect interface "
            "Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2020",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ip_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2020",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ipv6_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2020",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: L2 Pass 2 ACL (Service-Port-Channel512) has 2 "
            "redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2020",
        },
        {
            "status": "SUCCESS",
            "message": "Firewall admin state is in-service.",
            "section": "SERVICE-ACCELERATION CONFIG CONSISTENCY",
            "scope": "2021",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2021' is configured with dynamic module "
            "affinity (0)",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2021",
        },
        {
            "status": "SUCCESS",
            "message": "Module affinity matches for VLAN '2021' - "
            "Configured: 0, Programmed: 1-2",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2021",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2021' operational state 'forwarding ready' is "
            "consistent with admin state 'in-service'",
            "section": "SAS OPERATIONAL CONSISTENCY",
            "scope": "2021",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN access map "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2021'",
            "section": "SAS VLAN ACCESS MAP CONSISTENCY",
            "scope": "2021",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN filter "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2021'",
            "section": "SAS VLAN FILTER CONSISTENCY",
            "scope": "2021",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: Vlan 2021 has 2 redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2021",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-1(__epbr_dpu_inside___dpu_all_dpu_vlan_redir) "
            "on vlan 2021 has valid Redirect interface "
            "Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2021",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ip_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2021",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ipv6_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2021",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: L2 Pass 2 ACL (Service-Port-Channel512) has 2 "
            "redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2021",
        },
        {
            "status": "SUCCESS",
            "message": "Firewall admin state is in-service.",
            "section": "SERVICE-ACCELERATION CONFIG CONSISTENCY",
            "scope": "2022",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2022' is configured with dynamic module "
            "affinity (0)",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2022",
        },
        {
            "status": "SUCCESS",
            "message": "Module affinity matches for VLAN '2022' - "
            "Configured: 0, Programmed: 1-2",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2022",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2022' operational state 'forwarding ready' is "
            "consistent with admin state 'in-service'",
            "section": "SAS OPERATIONAL CONSISTENCY",
            "scope": "2022",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN access map "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2022'",
            "section": "SAS VLAN ACCESS MAP CONSISTENCY",
            "scope": "2022",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN filter "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2022'",
            "section": "SAS VLAN FILTER CONSISTENCY",
            "scope": "2022",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: Vlan 2022 has 2 redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2022",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-1(__epbr_dpu_inside___dpu_all_dpu_vlan_redir) "
            "on vlan 2022 has valid Redirect interface "
            "Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2022",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ip_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2022",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ipv6_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2022",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: L2 Pass 2 ACL (Service-Port-Channel512) has 2 "
            "redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2022",
        },
        {
            "status": "SUCCESS",
            "message": "Firewall admin state is in-service.",
            "section": "SERVICE-ACCELERATION CONFIG CONSISTENCY",
            "scope": "2023",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2023' is configured with dynamic module "
            "affinity (0)",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2023",
        },
        {
            "status": "SUCCESS",
            "message": "Module affinity matches for VLAN '2023' - "
            "Configured: 0, Programmed: 1-2",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2023",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2023' operational state 'forwarding ready' is "
            "consistent with admin state 'in-service'",
            "section": "SAS OPERATIONAL CONSISTENCY",
            "scope": "2023",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN access map "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2023'",
            "section": "SAS VLAN ACCESS MAP CONSISTENCY",
            "scope": "2023",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN filter "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2023'",
            "section": "SAS VLAN FILTER CONSISTENCY",
            "scope": "2023",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: Vlan 2023 has 2 redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2023",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-1(__epbr_dpu_inside___dpu_all_dpu_vlan_redir) "
            "on vlan 2023 has valid Redirect interface "
            "Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2023",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ip_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2023",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ipv6_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2023",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: L2 Pass 2 ACL (Service-Port-Channel512) has 2 "
            "redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2023",
        },
        {
            "status": "SUCCESS",
            "message": "Firewall admin state is in-service.",
            "section": "SERVICE-ACCELERATION CONFIG CONSISTENCY",
            "scope": "2024",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2024' is configured with dynamic module "
            "affinity (0)",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2024",
        },
        {
            "status": "SUCCESS",
            "message": "Module affinity matches for VLAN '2024' - "
            "Configured: 0, Programmed: 1-2",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2024",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2024' operational state 'forwarding ready' is "
            "consistent with admin state 'in-service'",
            "section": "SAS OPERATIONAL CONSISTENCY",
            "scope": "2024",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN access map "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2024'",
            "section": "SAS VLAN ACCESS MAP CONSISTENCY",
            "scope": "2024",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN filter "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2024'",
            "section": "SAS VLAN FILTER CONSISTENCY",
            "scope": "2024",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: Vlan 2024 has 2 redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2024",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-1(__epbr_dpu_inside___dpu_all_dpu_vlan_redir) "
            "on vlan 2024 has valid Redirect interface "
            "Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2024",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ip_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2024",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ipv6_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2024",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: L2 Pass 2 ACL (Service-Port-Channel512) has 2 "
            "redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2024",
        },
        {
            "status": "SUCCESS",
            "message": "Firewall admin state is in-service.",
            "section": "SERVICE-ACCELERATION CONFIG CONSISTENCY",
            "scope": "2025",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2025' is configured with dynamic module "
            "affinity (0)",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2025",
        },
        {
            "status": "SUCCESS",
            "message": "Module affinity matches for VLAN '2025' - "
            "Configured: 0, Programmed: 1-2",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2025",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2025' operational state 'forwarding ready' is "
            "consistent with admin state 'in-service'",
            "section": "SAS OPERATIONAL CONSISTENCY",
            "scope": "2025",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN access map "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2025'",
            "section": "SAS VLAN ACCESS MAP CONSISTENCY",
            "scope": "2025",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN filter "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2025'",
            "section": "SAS VLAN FILTER CONSISTENCY",
            "scope": "2025",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: Vlan 2025 has 2 redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2025",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-1(__epbr_dpu_inside___dpu_all_dpu_vlan_redir) "
            "on vlan 2025 has valid Redirect interface "
            "Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2025",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ip_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2025",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ipv6_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2025",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: L2 Pass 2 ACL (Service-Port-Channel512) has 2 "
            "redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2025",
        },
        {
            "status": "SUCCESS",
            "message": "Firewall admin state is in-service.",
            "section": "SERVICE-ACCELERATION CONFIG CONSISTENCY",
            "scope": "2028",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2028' is configured with dynamic module "
            "affinity (0)",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2028",
        },
        {
            "status": "SUCCESS",
            "message": "Module affinity matches for VLAN '2028' - "
            "Configured: 0, Programmed: 1-2",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2028",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2028' operational state 'forwarding ready' is "
            "consistent with admin state 'in-service'",
            "section": "SAS OPERATIONAL CONSISTENCY",
            "scope": "2028",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN access map "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2028'",
            "section": "SAS VLAN ACCESS MAP CONSISTENCY",
            "scope": "2028",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN filter "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2028'",
            "section": "SAS VLAN FILTER CONSISTENCY",
            "scope": "2028",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: Vlan 2028 has 2 redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2028",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-1(__epbr_dpu_inside___dpu_all_dpu_vlan_redir) "
            "on vlan 2028 has valid Redirect interface "
            "Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2028",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ip_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2028",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ipv6_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2028",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: L2 Pass 2 ACL (Service-Port-Channel512) has 2 "
            "redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2028",
        },
        {
            "status": "SUCCESS",
            "message": "Firewall admin state is in-service.",
            "section": "SERVICE-ACCELERATION CONFIG CONSISTENCY",
            "scope": "2029",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2029' is configured with dynamic module "
            "affinity (0)",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2029",
        },
        {
            "status": "SUCCESS",
            "message": "Module affinity matches for VLAN '2029' - "
            "Configured: 0, Programmed: 1-2",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2029",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2029' operational state 'forwarding ready' is "
            "consistent with admin state 'in-service'",
            "section": "SAS OPERATIONAL CONSISTENCY",
            "scope": "2029",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN access map "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2029'",
            "section": "SAS VLAN ACCESS MAP CONSISTENCY",
            "scope": "2029",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN filter "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2029'",
            "section": "SAS VLAN FILTER CONSISTENCY",
            "scope": "2029",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: Vlan 2029 has 2 redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2029",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-1(__epbr_dpu_inside___dpu_all_dpu_vlan_redir) "
            "on vlan 2029 has valid Redirect interface "
            "Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2029",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ip_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2029",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ipv6_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2029",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: L2 Pass 2 ACL (Service-Port-Channel512) has 2 "
            "redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2029",
        },
        {
            "status": "SUCCESS",
            "message": "Firewall admin state is in-service.",
            "section": "SERVICE-ACCELERATION CONFIG CONSISTENCY",
            "scope": "2030",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2030' is configured with dynamic module "
            "affinity (0)",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2030",
        },
        {
            "status": "SUCCESS",
            "message": "Module affinity matches for VLAN '2030' - "
            "Configured: 0, Programmed: 1-2",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2030",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2030' operational state 'forwarding ready' is "
            "consistent with admin state 'in-service'",
            "section": "SAS OPERATIONAL CONSISTENCY",
            "scope": "2030",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN access map "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2030'",
            "section": "SAS VLAN ACCESS MAP CONSISTENCY",
            "scope": "2030",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN filter "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2030'",
            "section": "SAS VLAN FILTER CONSISTENCY",
            "scope": "2030",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: Vlan 2030 has 2 redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2030",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-1(__epbr_dpu_inside___dpu_all_dpu_vlan_redir) "
            "on vlan 2030 has valid Redirect interface "
            "Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2030",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ip_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2030",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ipv6_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2030",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: L2 Pass 2 ACL (Service-Port-Channel512) has 2 "
            "redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2030",
        },
        {
            "status": "SUCCESS",
            "message": "Firewall admin state is in-service.",
            "section": "SERVICE-ACCELERATION CONFIG CONSISTENCY",
            "scope": "2031",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2031' is configured with dynamic module "
            "affinity (0)",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2031",
        },
        {
            "status": "SUCCESS",
            "message": "Module affinity matches for VLAN '2031' - "
            "Configured: 0, Programmed: 1-2",
            "section": "SAS MODULE AFFINITY CONSISTENCY",
            "scope": "2031",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN '2031' operational state 'forwarding ready' is "
            "consistent with admin state 'in-service'",
            "section": "SAS OPERATIONAL CONSISTENCY",
            "scope": "2031",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN access map "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2031'",
            "section": "SAS VLAN ACCESS MAP CONSISTENCY",
            "scope": "2031",
        },
        {
            "status": "SUCCESS",
            "message": "VLAN filter "
            "'__epbr_dpu_inside___dpu_all_dpu_vlan_redir' "
            "matches policy '__dpu_all_dpu_vlan_redir' for VLAN "
            "'2031'",
            "section": "SAS VLAN FILTER CONSISTENCY",
            "scope": "2031",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: Vlan 2031 has 2 redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2031",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-1(__epbr_dpu_inside___dpu_all_dpu_vlan_redir) "
            "on vlan 2031 has valid Redirect interface "
            "Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2031",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ip_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2031",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: policy: SVC Redir L2 Policy "
            "Pass-2(__epbr_ipv6_dpu_post_fwd_all) on interface "
            "Service-Port-Channel512 has valid Redirect "
            "interface Service-Port-Channel512 in HW",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2031",
        },
        {
            "status": "SUCCESS",
            "message": "ACL: L2 Pass 2 ACL (Service-Port-Channel512) has 2 "
            "redirect rule(s)",
            "section": "SAS VLAN TCAM REDIRECT CONSISTENCY",
            "scope": "2031",
        },
    ]
}
