--------------------------------------------------------------------------------
                                      New                                       
--------------------------------------------------------------------------------

* iosxe
    * Added ShowLispMultihomingSiteIdValueServerPrefix
        * Supports ``show lisp multihoming site-id {site_id} server {prefix}``.
        * Supports ``show lisp multihoming site-id {site_id} server detail``.
    * Added ShowFlowMonitorCacheCount
        * Parse show flow monitor {name} cache | count {match}.
        * Require an explicit numeric count; reject blank or unrecognized output.
        * Add captured numeric-count output and empty-output coverage.
    * Added ShowPlatformSoftwareFedSwitchWdavcStileInfo
        * Parse show platform software fed switch {switch} wdavc function wdavc_stile_cp_show_info_ui.
        * Expose data-plane activation, graph count, request-queue state and response counters.
        * Add captured graph/queue output and empty-output coverage.
    * Added ShowPlatformSoftwareMemoryDatabaseFedObjects
        * Parse show platform software memory database fed switch {member}.
        * Aggregate created, destroyed and outstanding counts by object type.
        * Add captured object-counter output and empty-output coverage.
    * Added ShowLispMultihomingSiteIdAllDatabase
        * Supports ``show lisp multihoming site-id * database``.
    * Added ShowLispMultihomingSiteIdValueDatabase
        * Supports ``show lisp multihoming site-id {site_id} database``.
    * Modified ShowLispMultihomingSiteIdValueDatabase
        * Added support for ``show lisp multihoming site-id {site_id} database {prefix}``.
    * Added ShowIpMfibRouteCount
        * show ip mfib count
        * Returns per-group source and packet totals once under the group tree, alongside source forwarding counters.
    * Added ShowFlowcontrolInterface
        * Parses show flowcontrol interface output.
        * Captures send and receive flow-control admin/oper states and pause counters.
        * Supports legacy output with a single state column.
    * Added ShowEthernetServiceInstanceMacDynamicStatistics
        * show ethernet service instance id {service_instance_id} interface {interface} mac dynamic statistics
    * Added ShowPlatformSoftwareUrpfConfiguration
        * show platform software urpf FP active configuration {address_family} interface {interface}
    * Added ShowPlatformHardwareQfpActiveFeatureCefMplsUrpf
        * show platform hardware qfp active feature cef-mpls urpf {interface} {address_family}
    * Added ShowPlatformHardwareQfpActiveFeatureAclTree
        * show platform hardware qfp active feature acl tree
    * Added ShowPlatformHardwareQfpActiveFeatureAlgStatisticsSipL7dataCallid
        * show platform hardware qfp active feature alg statistics sip l7data callid {callid}
    * Added ShowPlatformSoftwareFedOifsetConfig for the active and switch active OIFSET config commands, parsing L3M Stats Prefer state and Route Max Entries under the layer3_max_scale key.
    * Added C9500X abstraction wrappers that inherit C9550 parsers for
        * show environment all
    * Added AcmReplaceDiff
        * acm replace {configlet_file} diff
    * Modified AcmReplaceValidate
        * Added support for the no-diff output
            * acm replace {configlet_file} validate
            * Config diff empty. No Diff to Validate/Apply
    * Added ShowPlatformHardwareQfpActiveFeatureAicEngineStatus
        * show platform hardware qfp active feature aic {protocol} engine status
    * Added ShowPlatformHardwareQfpActiveFeatureAicEngineAll
        * show platform hardware qfp active feature aic {protocol} engine all
    * Added ShowPlatformHardwareQfpActiveFeatureAicPolicyAll
        * show platform hardware qfp active feature aic {protocol} policy all
    * Added ShowPlatformHardwareQfpActiveFeatureAicPolicyLast
        * show platform hardware qfp active feature aic {protocol} policy last
    * Added ShowPlatformHardwareQfpActiveFeatureAicSmtpSigTableCurrent
        * show platform hardware qfp active feature aic smtp sig-table current
    * Added ShowPlatformHardwareQfpActiveFeatureAlgMemory
        * show platform hardware qfp active feature alg memory
    * Added ShowPlatformHardwareQfpActiveFeatureAlgStatisticsImap
        * show platform hardware qfp active feature alg statistics imap
    * Added optional enabled and disabled L3 multicast Stats capacities to ShowSdmPrefer while preserving the existing L3 multicast field and older output formats.
    * Modified ShowCryptoGdoiGmDataplanCounter
        * Added ``show crypto gdoi gm dataplane counters``.
        * Parse encrypt/decrypt, invalid-SA, encapsulation/decapsulation failure, and internal-error counters into distinct fields.
    * Added ShowLispMultihomingSiteIdAllServerDetail
        * Supports ``show lisp multihoming site-id * server detail``.
    * Added ShowPlatformOirStates
        * Parses show platform oir states.
        * Captures card type, provisioning, OIR state and configuration register.
        * Supports the optional FRU type, port count and state table on supported switches.
    * Added ShowLispMultihomingSiteIdValueServer
        * Supports ``show lisp multihoming site-id {site_id} server``.
        * The ``site_id`` argument accepts a numeric site ID or ``*``.
    * Added ShowLispMultihomingSiteIdValueInstanceIdValueServer
        * Supports ``show lisp multihoming site-id {site_id} instance-id {instance_id} server``.
        * The ``instance_id`` argument accepts a numeric instance ID or ``*``.
    * Added ShowLispMultihomingSiteIdValueInstanceIdValueServerDetail
        * Supports ``show lisp multihoming site-id {site_id} instance-id {instance_id} server detail``.
    * Added ShowLispMultihomingSiteIdValueStatistics
        * Supports ``show lisp multihoming site-id {site_id} statistics``.
    * Modified ShowLispMultihomingSiteId
        * Added support for peers whose state is reported as ``reachable``.
        * Normalized DF active and standby values as strings.
    * Added ShowPlatformSoftwareProcessListRPActiveName
        * show platform software process list RP active name {process}
    * Added ShowPlatformSoftwareIpActiveCefSummary
        * show platform software ip {slot} active cef summary
    * Added ShowPlatformSoftwareIpv6ActiveCefSummary
        * show platform software ipv6 {slot} active cef summary
    * Added ShowLispMultihomingSiteIdValueInstanceIdValueDatabase
        * Supports ``show lisp multihoming site-id {site_id} instance-id {instance_id} database``.
        * Supports ``show lisp multihoming site-id {site_id} instance-id * database``.
    * Added ShowLispMultihomingSiteIdValueInstanceIdValue
        * Supports ``show lisp multihoming site-id {site_id} instance-id {instance_id}``.
    * Added ShowLispMultihomingSiteIdValueInstanceIdAll
        * Supports ``show lisp multihoming site-id {site_id} instance-id *``.

* nxos
    * Added ShowIpv6MldSnoopingGroups
        * show ipv6 mld snooping groups
    * Added ShowBgpIpv6UnicastPrefix
        * show bgp ipv6 unicast {prefix}
    * Added ShowSystemMode
        * show system mode
    * Added ShowServiceAccelerationStatus
        * Allow direct parsing with optional detail or details selection.
        * Use a standard detail placeholder for fuzzy command lookup.
        * show service-acceleration status
        * show service-acceleration status detail
        * show service-acceleration status details
    * Added ShowServiceAccelerationHaStatus
        * Allow direct parsing without a command argument.
        * show service-acceleration high-availability status
    * Added ShowServiceAccelerationAgentStatus
        * Allow direct parsing without a command argument.
        * show system internal service-acceleration agent status
    * Added ShowInterfaceCountersBrief
        * Require the interface argument for direct parser calls.
        * show interface {interface} counters brief
        * Retain the displayed rate unit and each averaging interval.
    * Added ShowSasConsistencyChecker
        * Select the command through the vrf or vlan argument.
        * show consistency-checker service-acceleration vrf {vrf}
        * show consistency-checker service-acceleration vlan {vlan}
        * Retain every success, failure and warning, including VLAN ranges.
    * Added ShowSoftwareAuthenticityRunning
        * show software authenticity running
    * Added ShowPortSecurity
        * show port-security
    * Added ShowPortSecurityInterface
        * show port-security interface {interface}
    * Added ShowVrrpSummary
        * show vrrp summary
    * Added ShowFlowRtpErrorsActiveIpv4
        * show flow rtp errors active ipv4
    * Added ShowFipsStatus
        * show fips status
    * Added SlotDpuFlowSummary
        * slot {slot} dpu {dpu} quoted "dpctl show flow --summary"
        * slot {slot} dpu {dpu} dpctl show flow --summary
    * Added SlotDpuHaPeers
        * Normalize statistic names to snake_case.
        * slot {slot} dpu {dpu} quoted "dpctl hs ha peers show"
        * slot {slot} dpu {dpu} dpctl hs ha peers show
    * Added SlotDpuFlows
        * Treat header-only responses as empty parser output.
        * slot {slot} dpu {dpu} quoted "dpctl show flow"
    * Added SlotDpuPipelineStatistics
        * slot {slot} dpu {dpu} quoted "dpctl show pipeline statistics datapath-assist"
    * Added SlotDpuPortStatistics
        * Use canonical interface names for port counter keys.
        * slot {slot} dpu {dpu} quoted "pdsctl show port statistics"
    * Added ShowVpcConsistencyParametersGlobal
        * show vpc consistency-parameters global
    * Added ShowForwardingRouteSummary
        * show forwarding route summary
    * Added ShowL2Mroute
        * show l2 mroute
    * Added ShowSystemInternalDmeCandidateList
        * show system internal dme candidate-list
    * Added ShowVpcOrphanPorts
        * show vpc orphan-ports
    * Added ShowForwardingInternalTraceMfibV4RouteHistory
        * show forwarding internal trace mfib v4-route-history
    * Added ShowDockerboxStatus
        * show dockerbox status
    * Modified ShowIpIgmpSnoopingGroups
        * show ip igmp snooping groups vlan {vlan}
    * Modified ShowIpv6MrouteSummary
        * show ipv6 mroute summary count
    * Added ShowGrpcGnmiServiceStatistics
        * show grpc gnmi service statistics
    * Added ShowIpMrouteSharedTreeVrfAll
        * show ip mroute shared-tree vrf all
    * Added ShowBgpIpv4UnicastPathAttributeUnknown
        * show bgp ipv4 unicast path-attribute unknown
    * Added ServiceAccelerationAgentDpuHealth
        * Allow direct parsing without a command argument.
        * service system hypershield connect session ./agwctl show_dpu
    * Added ServiceAccelerationAgentPolicies
        * Allow direct parsing without a command argument.
        * service system hypershield connect session ./agwctl policies show
    * Added RunBashDockerPs
        * Allow direct parsing without a command argument.
        * run bash sudo docker ps
    * Added RunBashDockerImages
        * Allow direct parsing without a command argument.
        * run bash sudo docker images
        * Support legacy and ANSI-colored current image tables.
    * Added ShowRunningConfigAaa
        * show running-config aaa
        * Parse NX-OS and BIOS version values from the configuration header
    * Added ShowSegmentRoutingMplsIpv4ConnectedPrefixSidMap
        * show segment-routing mpls ipv4 connected-prefix-sid-map
    * Added ShowRunSecurityAll
        * show run security all
        * show running-config | include idle
    * Added ShowIpBgp
        * show ip bgp {route}
    * Modified ShowIpIgmpSnoopingGroups
        * show ip igmp snooping groups vlan 100 detail
    * Added ShowIpIgmpInternalHostProxySgCache
        * show ip igmp internal host-proxy sg-cache
    * Added ShowPortSecurity
        * show port-security

* utils
    * Modified parser command lookup
        * Added optional {argument_name:regex_pattern} constraints for standalone and embedded arguments, validated with a full regex match.
        * Preserved unconstrained arguments and allowed invalid regex constraints with a warning.
        * Added a 50 ms constraint-matching timeout using the regex dependency; timed-out matches and matcher failures warn and reject the candidate.
        * Updated command rendering and ambiguity resolution to handle constrained arguments, including regex quantifiers.

* iosxr
    * Added support for `show evpn ethernet-segment carving detail`
        * View which EVIs are elected or not elected as Designated Forwarder (DF) for each Ethernet Segment.
        * Supports output that omits the redundancy status.

--------------------------------------------------------------------------------
                                      Fix                                       
--------------------------------------------------------------------------------

* iosxe
    * Updated ShowRouteMapAllSchema schema
        * Support of 'match track <number>'
    * Updated ShowRouteMapAll class to parse and store track number
    * Modified ShowFlowMonitorCache and ShowFlowMonitorCacheRecord
        * Parse application names, connection-oriented keys, directions and endpoint counters.
        * Keep transport-first and connection-first records separate without overwriting explicit totals.
        * Preserve zero-based entry keys for transport-first output.
        * Recognize explicit no-cache output without treating blank output as a cleared cache.
        * Preserve existing commands and positional signatures.
        * Update expected results for newly parsed fields and preserved records.
        * Keep existing captured CLI output files unchanged.
    * Modified ShowPlatformSoftwareFedSwitchWdavcFlows
        * Retain HW/SW timer state alongside the existing timeout duration.
        * Preserve hardware/software coverage and add captured IPv6 output.
        * Update expected results for the newly parsed timer state.
    * Modified ShowPlatformSoftwareFedSwitchFnfFlowTableMonId
        * Expose WDAVC-awareness state alongside the existing flow fields.
        * Preserve command forms and support captured IPv4 and IPv6 rows.
        * Update expected results without changing existing captured outputs.
    * Modified ShowPlatformHardwareQfpActiveFeatureAlgMemory
        * Return no parsed data for empty or whitespace-only CLI output.
    * Modified ShowPlatformHardwareQfpActiveFeatureAicEngineStatus
        * Return no parsed data for empty or whitespace-only CLI output.
        * Correct the golden fixture to supply the required protocol argument.
    * Modified ShowPlatformHardwareQfpActiveFeatureAicEngineAll
        * Return no parsed data for empty or whitespace-only CLI output.
        * Correct the golden fixture to supply the required protocol argument.
    * Modified ShowPlatformHardwareQfpActiveFeatureAicPolicyAll
        * Return no parsed data for empty or whitespace-only CLI output.
        * Correct the golden fixture to supply the required protocol argument.
    * Modified ShowPlatformHardwareQfpActiveFeatureAicPolicyLast
        * Return no parsed data for empty or whitespace-only CLI output.
        * Correct the golden fixture to supply the required protocol argument.
    * Modified ShowPlatformHardwareQfpActiveFeatureAicSmtpSigTableCurrent
        * Return no parsed data for empty or whitespace-only CLI output.
    * Modified ShowPlatformSoftwareFedQosInterfaceSuperParser
        * Made IPv6 ACL ACE port fields optional when the command output omits them.
    * Modified ShowPlatformSoftwareFedSwitchWdavcFlows
        * Parse captured FL timer rows alongside the existing HW and SW forms.
        * Preserve unknown application names, non-final state, and packet counts.
        * Add golden coverage from captured unclassified flow output.
    * Modified ShowTrackSchema schema
        * Added prefix_length (int), vrf (str) and route_map (str)
        * Updated ShowTrack to match and store the new fields
    * Modified ShowCryptoIsakmpSa
        * Parse optional ISAKMP profile names following SA status.
    * Modified ShowPlatformHardwareQfpActiveInfrastructureBqsScheduleOutputDefaultInterface
        * Parse REM Schedule Info flow classes in QFP schedule output.
    * Modified ShowIpAccessLists
        * Parse standard ACL entries with logging and packet counters after wildcard bits.
    * Modified ShowIpInterface and ShowIpv6Interface
        * Parse uRPF counters.
    * Modified ShowCefInterfaceInternal
        * Parse IPv4 and IPv6 uRPF counters, including allow-self-ping and allow-default output.
    * Modified ShowPlatformSoftwareUrpfConfiguration
        * Parse multi-word interface flags.
    * Modified ShowPlatformConditions
        * Parse conditional debug state and feature output.
    * Modified ShowPlatformHardwareQfpActiveFeatureAlgStatisticsSipL7data
        * Parse call IDs from SIP ALG l7data output.
        * show platform hardware qfp active feature alg statistics sip l7data
    * Modified ShowPolicyMapInterface
        * Allow class-map output that omits a ``Match:`` line while preserving existing parsed fields.
        * Accept nested ``police.rate_bps`` and ``police.burst_bytes`` values in three-level policies.
    * Modified ShowCryptoEli
        * Parse output without global hardware fields or engine capability details while retaining parsed IPsec session counts.
    * Modified ShowWirelessInterfaceSummary
        * Added support for output that omits the NAT-IP Address column.
    * Modified ShowPolicyMapTypeInspectPmap
        * Allow inspect policy classes without an action line in the parser output.
    * Modified ShowPolicyMapTypeInspectZonePair
        * Allow actionless class-map statistics and counters in the parser output.
    * Modified ShowPolicyMapTypeInspectZonePairSessions
        * Allow class-map entries without a class-map action.
    * Modified ShowPlatformHardwareQfpActiveFeatureAlgStatisticsPop3
        * Parse the device's alternate spelling of the fragmented packet counter and include after-match counters.
    * Modified ShowLogging
        * Parse wrapped IOS syslog summaries and the IOS exception logging label.
        * Accept IOS-XE output that omits the persistent logging section.
    * Added ShowTrackRoute class to support 'show track ip|ipv6 route
    * Updated ShowTrack class
        * Support of 'show track <number>'
        * Extended state_description parsing to capture slash-separated values such as static/0/1
    * Modified ShowCryptoPkiCertificateVerbose
        * Accept certificates without a Key Usage extension while preserving existing parsed fields.
        * Add captured router self-signed certificate coverage without the extension.
    * Modified ShowInterfaceCounters
        * Always use the schema-defined ``port`` top-level key.
        * Added regression coverage for the reported C9500 output and Port-channel table headings.
    * Modified ShowCryptoGdoiGroup
        * Accept REG_GM lines with the optional ``(client_reg enabled)`` suffix.
        * Parse time-based anti-replay interval output.
    * Modified ShowEnvironmentAll for Catalyst 9300-family platforms
        * Updated the p1_2_3 regex to parse parenthesized airflow direction text, such as ``Front to Back (Port Inlet)``.
    * Modified ShowNveInterfaceDetail parser
        * Updated p5 regex and added optional field num_l2vni_cp_auto.
    * Modified ShowInterfacesSwitchport parser
        * Updated p11 regex.
    * Modified ShowPlatformSoftwareFedSwitchActivePtpDomain parser
        * Updated p2 and p4 regex as per the new format.
    * Modified ShowPlatformSoftwareFedSwitchActiveipecrexactroutesourceipdestinationip parser
        * Updated cli to accept ipv4 and ipv6 addresses.
    * Corrected blank-output handling in
        * ShowAdjacencyTunnelTunnelInternal
        * ShowCryptoAutovpnSession
        * ShowCryptoAutovpnSessionPeerno
        * ShowCryptoIsakmpSa
        * ShowCryptoIsakmpSaDetail
        * ShowCryptoPkiServerRequests
        * ShowCryptoPkiTimerDetail
        * ShowCryptoSocketsInternal
        * ShowIpDhcpBindingActiveCount
        * ShowNat64MappingsDynamic
        * ShowNat64StatisticsPrefixStateful
        * ShowPlatformHardwareIomdEthernetControllersPhyHistogram
        * ShowPlatformHardwareQfpActiveClassificationFeatureTcamUsage
        * ShowPlatformHardwareQfpActiveInfrastructureBqsStatus
        * ShowPlatformSoftwareFedActiveSdmFeature
        * ShowPlatformSoftwareFedIpIgmpSnoopingGroup
        * ShowRedundancyrpr
        * ShowSdwanTenantOmpPeers
        * ShowSdwanTenantOmpRoutes
        * ShowSdwanTenantSumary
        * ShowTemplateBrief
        * ShowTemplateInterfaceBindingTarget
        * ShowTemplateTemplate
        * ShowSdwanBfdHistory
        * ShowPlatformSoftwareFedPuntEntries
        * ShowPlatformSoftwareSteeringPolicyPermissions
        * ShowPlatformSoftwareSteeringPolicyService
        * ShowPlatformSoftwareSteeringPolicyServiceAll
        * ShowPlatformSoftwareSteeringPolicySummary
        * ShowVersion
        * ShowNveVni
        * ShowIpv6MldSnoopingMrouter
        * ShowIpIgmpSnoopingGroupsVlanHosts
        * ShowDeviceSensor
        * ShowCtsRolebasedSgtMapIp
        * ShowPlatformSoftwareFirewallRPActiveZones
        * ShowLispSessionCapabilityRLOC
        * ShowLispEthernetMapCachePrefix
    * Modified ShowIpv6MldSnoopingGroups
        * Honor supplied output without executing a device command.
    * Modified ShowPlatformSoftwareFirewallRPActiveZones
        * Attach the declared schema and allow absent parameter-map values.
    * Modified ShowLispEthernetMapCachePrefix
        * Register its schema with string address keys and retain output shape.
    * Modified ShowNat64StatisticsPrefixStateful
        * Honor supplied output and initialize the command before execution.
    * Corrected argument-specific empty fixtures for
        * ShowLispNamedServicesSubscriptionPrefix
        * ShowPlatformSoftwareObjectManagerF0Object
        * ShowPolicyFirewallSessionsPlatformV6SourceAddress
        * ShowPlatformSoftwareFirewallRPActiveVrfPmapBinding
        * ShowPlatformSoftwareFirewallRPActiveZones
        * ShowPlatformSoftwareObjectManagerF0ObjectIdentifier
        * ShowLispSessionCapability
        * ShowLispSessionCapabilityRLOC
        * ShowLispNamedServicesPublicationPrefix
        * ShowLispNamedServicesPublisher
        * ShowLispNamedServicesServer
        * ShowLispNamedServicesServerDetail
        * ShowLispNamedServicesServerSubscription
        * ShowLispNamedServicesServerSubscriptionPrefix
        * ShowLispNamedServicesSubscriber
        * ShowLispNamedServicesSubscription
        * ShowLispV6PublicationPrefix
        * ShowLispV4PublicationPrefix
        * ShowLispEthernetARServerSubscriptionPrefix
        * ShowLispEthernetARSubscription
        * ShowLispEthernetMapCache
        * ShowLispEthernetMapCachePrefix
        * ShowLispEthernetSubscription
        * ShowL2vpnEvpnVpwsVc
        * ShowIpv6MldSnoopingGroups
        * ShowDeviceSensor
    * Modified ShowPlatformSoftwareSteeringPolicyService
        * Corrected the active-switch argument in existing fixtures.
    * IE3K
        * Modified ShowFacilityAlarmStatus
            * Return no parsed data for blank CLI output.
    * RV1
        * Modified ShowProcessesCpuPlatformSorted
            * Corrected the golden fixture's Python dictionary syntax.
    * Modified ShowClassMapTypeInspect
        * Parse protocol-specific inspect class-map output, including the protocol, class-map name, match criteria, ID, and match statements.
    * Modified ShowPlatformSoftwareFedSwitchActivePbrInfoRouteMap
        * sequence_list made as optional.
    * Modified ShowCryptoIpsecSaInterface
        * p19 and p22 regular expressions updated.
    * Modified ShowIpNatStatistics
        * p3 regular expression updated to match the portchannel and sub interfaces correctly.
    * Updated ShowIpAccessLists parser to parse protocol-only role-based ACL ACEs
    * Modified ShowMerakiConfigUpdater
        * Added optional local_config_change_count (int) and last_local_config_change (str) fields in the output.
        * Preserve N/A when no local config change has occurred.
        * Retain support for output without these fields on older images.
    * Modified ShowPlatformSoftwareFedSwitchFnfFlowTableMonId
        * Parse flow tuples, packet and byte counters, creation and last-hit timestamps, and summary counts.
        * Accept explicit empty-ASIC output without an internal-monitor header.
        * Preserve existing command forms, positional arguments, and internal-monitor range output.
        * Add captured populated, zero-counter stale, and empty-ASIC golden coverage.
        * Accept captured flow rows ending with direction alone and retain the optional input/output direction.

* nxos
    * Modified ShowInterface
        * Add optional service_acceleration_dpu from observed Hardware output.
    * Modified ShowPortChannelDatabase
        * Support service-port-channel headers and service-Ethernet members.
        * Preserve existing positional output arguments and interface schema.
    * Modified ShowIpMrouteSummary
        * show ip mroute {group} summary
        * Added support for quoted and unquoted VRF headers.
        * Preserved direct command execution for default, VRF, and count summary forms.
    * Modified ShowEnvironment
        * Return no parsed data for blank CLI output.
    * Modified ShowNveInterfaceDetail
        * Moved a valid device output from empty to golden fixtures.

* iosxr
    * Modified ShowRedundancy
        * Added key <nsr_ready> into the schema.
        * Split pattern <p3_2> into <p3_4> and <p3_5> so the 'Standby node in <node> is NSR-<state>' line is stored under <nsr_ready> instead of overwriting <ready>. Output that reports both 'is ready' and 'is NSR-ready' previously kept only the NSR value, which made a ready standby indistinguishable from one that is not NSR ready. This changes the value reported under <ready> for such output.
        * Updated patterns <p3_4> and <p3_5> to accommodate the negated forms 'is not ready' and 'is not NSR-ready', which were previously dropped because the state could not span the space. <ready> and <nsr_ready> now report the negated state verbatim, so consumers must compare the value rather than test for the key's presence.
    * Modified ShowRedundancySummary
        * Updated regex pattern <p1> to accept 'NSR:Ready' without a space, as reported by NCS 5500/5700 and 8000 series.
        * Stopped discarding an 'Active/Primary Standby/Backup' row whose standby is 'N/A'. The row is now kept unless the node already has a standby recorded, so a chassis with no standby yields a node entry rather than an empty result.
        * Always report <redundancy_communication> when any node was parsed. It was previously emitted only for rows carrying a detail suffix, so it was absent from single-RP output.
    * Modified ShowControllersOptics
        * Parse N/A values in lane laser bias, TX power, and RX power fields.
    * Modified ShowControllersCoherentDSP
        * Added parsing for newer coherentDSP output with Bandwidth, LOS-P, FLEXO alarms, Q-Factor, Q-Margin, and C_FEC mode.
        * Parse any alarm code in KEY = value lines instead of fixed alarm groupings.
    * Modified ShowLslibCacheOspfLinksAttributes
        * Return no parsed data for blank CLI output.
    * Modified ShowOspfv3TopologyPrefixes
        * Corrected Python booleans and numeric area keys in the golden fixture.
    * Modified ShowBgpNeighborsAdvertisedCount
        * Corrected the neighbor-not-found empty fixture filename.
    * Modified ShowEvpnEthernetSegmentDetail, ShowEvpnEthernetSegmentEsiDetail, and ShowEvpnEthernetSegmentPrivate
        * Made <main_port.redundancy> optional because some IOS-XR output omits the Redundancy line. When present, the value is still parsed as before.

* utils
    * Modified folder-based parser unittests
        * Discover parser classes with golden fixtures when cli/empty is absent.
        * Generate an in-memory empty-output test when no empty fixtures exist.
        * Run every empty fixture and preserve argument and filename validation.
        * Added blank-output regressions for parsers exposed by discovery.
        * Accept only SchemaEmptyParserError as a passing empty-output result.
        * Report AttributeError as an unexpected parser error.

* cheetah
    * Modified ShowVersion
        * Return no parsed data for blank CLI output.

* ios
    * Modified ShowVersion
        * Inherit the corrected IOSXE blank-output handling.

* asa
    * Modified ShowNameif
        * Return no parsed data for blank output before invoking parsergen.
    * Modified ShowFailover
        * Return no parsed data for blank output before invoking parsergen.

* viptela
    * Modified ShowOrchestratorReverseProxyMapping
        * Return no parsed data for blank CLI output.

--------------------------------------------------------------------------------
                                    Modified                                    
--------------------------------------------------------------------------------

* iosxe
    * Modified ShowDeviceTrackingAnchors
        * Added optional VLAN status parsing for READY and NOT-READY outputs.
        * Updated fixtures to cover READY and NOT-READY VLAN status.
