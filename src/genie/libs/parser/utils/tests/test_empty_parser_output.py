"""Empty-output regressions exposed by fixture-independent discovery."""

import importlib
import unittest
from unittest.mock import Mock

from genie.metaparser.util.exceptions import SchemaEmptyParserError


PARSERS = [
    ('cheetah.show_platform', 'ShowVersion', {}),
    ('iosxe.show_adjacency', 'ShowAdjacencyTunnelTunnelInternal', {}),
    ('iosxe.show_crypto', 'ShowCryptoAutovpnSession', {}),
    ('iosxe.show_crypto', 'ShowCryptoAutovpnSessionPeerno', {}),
    ('iosxe.show_crypto', 'ShowCryptoIsakmpSa', {}),
    ('iosxe.show_crypto', 'ShowCryptoIsakmpSaDetail', {}),
    ('iosxe.show_crypto', 'ShowCryptoPkiServerRequests', {}),
    ('iosxe.show_crypto', 'ShowCryptoPkiTimerDetail', {}),
    ('iosxe.show_crypto', 'ShowCryptoSocketsInternal', {}),
    ('iosxe.ie3k.show_alarm', 'ShowFacilityAlarmStatus', {}),
    ('iosxe.show_ip', 'ShowIpDhcpBindingActiveCount', {}),
    ('iosxe.show_lisp_named_services',
     'ShowLispNamedServicesSubscriptionPrefix',
     {'instance_id': '4', 'eid_prefix': 'firewall'}),
    ('iosxe.show_nat', 'ShowNat64MappingsDynamic', {}),
    ('iosxe.show_nat', 'ShowNat64StatisticsPrefixStateful', {}),
    ('iosxe.show_platform',
     'ShowPlatformHardwareIomdEthernetControllersPhyHistogram',
     {'iomd': '1', 'phy': '0'}),
    ('iosxe.show_platform_hardware',
     'ShowPlatformHardwareQfpActiveClassificationFeatureTcamUsage', {}),
    ('iosxe.show_platform_hardware',
     'ShowPlatformHardwareQfpActiveInfrastructureBqsStatus', {}),
    ('iosxe.show_platform_hardware_aic',
     'ShowPlatformHardwareQfpActiveFeatureAlgMemory',
     {'command': 'show platform hardware qfp active feature alg memory'}),
    ('iosxe.show_platform_hardware_aic',
     'ShowPlatformHardwareQfpActiveFeatureAicEngineStatus',
     {'protocol': 'imap'}),
    ('iosxe.show_platform_hardware_aic',
     'ShowPlatformHardwareQfpActiveFeatureAicEngineAll',
     {'protocol': 'imap'}),
    ('iosxe.show_platform_hardware_aic',
     'ShowPlatformHardwareQfpActiveFeatureAicPolicyAll',
     {'protocol': 'imap'}),
    ('iosxe.show_platform_hardware_aic',
     'ShowPlatformHardwareQfpActiveFeatureAicPolicyLast',
     {'protocol': 'imap'}),
    ('iosxe.show_platform_hardware_aic',
     'ShowPlatformHardwareQfpActiveFeatureAicSmtpSigTableCurrent',
     {'command': 'show platform hardware qfp active feature aic smtp '
                 'sig-table current'}),
    ('iosxe.show_platform_software_fed',
     'ShowPlatformSoftwareFedActiveSdmFeature', {}),
    ('iosxe.show_platform_software_fed_ip',
     'ShowPlatformSoftwareFedIpIgmpSnoopingGroup', {}),
    ('iosxe.show_platform_software',
     'ShowPlatformSoftwareObjectManagerF0Object',
     {'switch': 'switch', 'object': 'object'}),
    ('iosxe.show_redundancy', 'ShowRedundancyrpr', {}),
    ('iosxe.show_sdwan', 'ShowSdwanTenantOmpPeers', {}),
    ('iosxe.show_sdwan', 'ShowSdwanTenantOmpRoutes', {}),
    ('iosxe.show_sdwan', 'ShowSdwanTenantSumary', {}),
    ('iosxr.show_lslib', 'ShowLslibCacheOspfLinksAttributes',
     {'process_id': 1}),
    ('nxos.show_environment', 'ShowEnvironment', {}),
    ('viptela.show_orchestrator', 'ShowOrchestratorReverseProxyMapping', {}),
    ('iosxe.show_template', 'ShowTemplateBrief', {}),
    ('iosxe.show_template',
     'ShowTemplateInterfaceBindingTarget',
     {'interface': 'GigabitEthernet1/0/1'}),
    ('iosxe.show_template', 'ShowTemplateTemplate', {'template': 'test'}),
    ('iosxe.show_sdwan', 'ShowSdwanBfdHistory', {}),
    ('iosxe.show_policy_firewall',
     'ShowPolicyFirewallSessionsPlatformV6SourceAddress',
     {'address': '2001:1::1'}),
    ('iosxe.show_platform_software_fed_punt',
     'ShowPlatformSoftwareFedPuntEntries',
     {'mode': 'active'}),
    ('iosxe.show_platform_software',
     'ShowPlatformSoftwareFirewallRPActiveVrfPmapBinding',
     {'processor': 'FP'}),
    ('iosxe.show_platform_software',
     'ShowPlatformSoftwareFirewallRPActiveZones',
     {'processor': 'FP'}),
    ('iosxe.show_platform_software',
     'ShowPlatformSoftwareObjectManagerF0ObjectIdentifier',
     {'object': '2036', 'object_identifier': 'downlinks'}),
    ('iosxe.show_platform_software',
     'ShowPlatformSoftwareSteeringPolicyPermissions',
     {'switch': 'active', 'sgt': '3053', 'dgt': '4003'}),
    ('iosxe.show_platform_software',
     'ShowPlatformSoftwareSteeringPolicyService',
     {'switch': 'active', 'service_id': '3861840337'}),
    ('iosxe.show_platform_software',
     'ShowPlatformSoftwareSteeringPolicyServiceAll',
     {}),
    ('iosxe.show_platform_software',
     'ShowPlatformSoftwareSteeringPolicySummary',
     {}),
    ('iosxe.show_platform', 'ShowVersion', {}),
    ('iosxe.show_nve', 'ShowNveVni', {}),
    ('iosxe.show_lisp_session',
     'ShowLispSessionCapability',
     {'vrf': 'default'}),
    ('iosxe.show_lisp_session',
     'ShowLispSessionCapabilityRLOC',
     {'vrf': 'default', 'rloc': '66.66.66.66'}),
    ('iosxe.show_lisp_named_services',
     'ShowLispNamedServicesPublicationPrefix',
     {'instance_id': '4', 'eid_prefix': 'firewall'}),
    ('iosxe.show_lisp_named_services',
     'ShowLispNamedServicesPublisher',
     {'lisp_id': '0', 'instance_id': '4'}),
    ('iosxe.show_lisp_named_services',
     'ShowLispNamedServicesServer',
     {'lisp_id': 'all', 'instance_id': '*'}),
    ('iosxe.show_lisp_named_services',
     'ShowLispNamedServicesServerDetail',
     {'lisp_id': 0, 'instance_id': 4}),
    ('iosxe.show_lisp_named_services',
     'ShowLispNamedServicesServerSubscription',
     {'lisp_id': 0, 'instance_id': '4'}),
    ('iosxe.show_lisp_named_services',
     'ShowLispNamedServicesServerSubscriptionPrefix',
     {'instance_id': '4100'}),
    ('iosxe.show_lisp_named_services',
     'ShowLispNamedServicesSubscriber',
     {'instance_id': '4'}),
    ('iosxe.show_lisp_named_services',
     'ShowLispNamedServicesSubscription',
     {'lisp_id': 0, 'instance_id': '4'}),
    ('iosxe.show_lisp_ipv6',
     'ShowLispV6PublicationPrefix',
     {'instance_id': '4100'}),
    ('iosxe.show_lisp_ipv4',
     'ShowLispV4PublicationPrefix',
     {'instance_id': '4100', 'eid_prefix': '192.168.1.71/32'}),
    ('iosxe.show_lisp',
     'ShowLispEthernetARServerSubscriptionPrefix',
     {'lisp_id': 0, 'instance_id': '4100', 'eid_prefix': '192.168.1.3'}),
    ('iosxe.show_lisp',
     'ShowLispEthernetARSubscription',
     {'lisp_id': 0, 'instance_id': '1023'}),
    ('iosxe.show_lisp', 'ShowLispEthernetMapCache', {'instance_id': '8188'}),
    ('iosxe.show_lisp',
     'ShowLispEthernetMapCachePrefix',
     {'instance_id': '8188', 'eid_prefix': '0017.0100.0001'}),
    ('iosxe.show_lisp',
     'ShowLispEthernetSubscription',
     {'lisp_id': 0, 'instance_id': '1023'}),
    ('iosxe.show_l2vpn', 'ShowL2vpnEvpnVpwsVc', {'vc_id': 10}),
    ('iosxe.show_ipv6_mld_group',
     'ShowIpv6MldSnoopingGroups',
     {'vlan_id': '100'}),
    ('iosxe.show_ipv6_mld_group', 'ShowIpv6MldSnoopingMrouter', {}),
    ('iosxe.show_igmp', 'ShowIpIgmpSnoopingGroupsVlanHosts', {}),
    ('iosxe.show_device', 'ShowDeviceSensor', {'cache_all': 'all'}),
    ('iosxe.show_cts', 'ShowCtsRolebasedSgtMapIp', {'ip': '20.1.1.2'}),
    ('ios.show_platform', 'ShowVersion', {}),
    ('asa.show_nameif', 'ShowNameif', {}),
    ('asa.show_failover', 'ShowFailover', {}),
    ('iosxe.show_platform', 'ShowVersion', {'is_standby': True}),
]


class TestEmptyParserOutput(unittest.TestCase):

    def parsers(self):
        for module, name, overrides in PARSERS:
            cls = getattr(importlib.import_module(
                f'genie.libs.parser.{module}'), name)
            yield cls, dict(overrides)

    def test_supplied_blank_output_does_not_execute_commands(self):
        for cls, arguments in self.parsers():
            for output in ('', ' \n\t'):
                with self.subTest(parser=cls.__name__, output=output):
                    device = Mock()
                    with self.assertRaises(SchemaEmptyParserError):
                        cls(device=device).parse(output=output, **arguments)
                    device.execute.assert_not_called()

    def test_empty_device_response_raises_empty_parser_error(self):
        for cls, arguments in self.parsers():
            with self.subTest(parser=cls.__name__):
                device = Mock()
                device.execute.return_value = ''
                with self.assertRaises(SchemaEmptyParserError):
                    cls(device=device).parse(**arguments)
                device.execute.assert_called_once()


if __name__ == '__main__':
    unittest.main()
