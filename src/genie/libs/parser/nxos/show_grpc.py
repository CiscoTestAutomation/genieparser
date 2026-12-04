"""NX-OS parser for the ``show grpc gnmi service statistics`` command."""

# Python
import re

# Metaparser
from genie.metaparser import MetaParser
from genie.metaparser.util.schemaengine import Any


class ShowGrpcGnmiServiceStatisticsSchema(MetaParser):
    """Schema for ``show grpc gnmi service statistics``."""

    schema = {
        'grpc_endpoint': {
            Any(): {
                'server_address': str,
                'certificate': {
                    'not_before': str,
                    'not_after': str,
                },
                'client_root_certificate': {
                    'not_before': str,
                    'not_after': str,
                },
                'statistics': {
                    'max_concurrent_calls': int,
                    'listen_calls': int,
                    'active_calls': int,
                    'keepalive_timeout': int,
                    'number_of_created_calls': int,
                    'number_of_bad_calls': int,
                    'subscription': {
                        'stream': int,
                        'once': int,
                        'poll': int,
                    },
                    'max_gnmi_get_concurrent': int,
                    'max_grpc_message_size': int,
                    'gnmi_synchronous_calls': int,
                    'gnmi_synchronous_errors': int,
                    'gnmi_adapter_errors': int,
                    'gnmi_dtx_errors': int,
                },
            },
        },
    }


class ShowGrpcGnmiServiceStatistics(ShowGrpcGnmiServiceStatisticsSchema):
    """Parser for ``show grpc gnmi service statistics``."""

    cli_command = 'show grpc gnmi service statistics'

    def cli(self, command, output=None, **kwargs):
        if output is None:
            output = self.device.execute(command)

        ret_dict = {}
        current_endpoint = None
        current_certificate_field = None

        # gRPC Endpoint
        p1 = re.compile(r'^gRPC +Endpoint$')

        # Vrf            : management
        # Server address : [::]:50051
        # Cert notBefore : Mar 13 19:05:24 2020 GMT
        # Cert notAfter  : Nov 20 19:05:24 2033 GMT
        # Client Root Cert notBefore : n/a
        # Client Root Cert notAfter  : n/a
        p2 = re.compile(
            r'^(?P<label>Vrf|Server +address|Cert +notBefore|'
            r'Cert +notAfter|Client +Root +Cert +notBefore|'
            r'Client +Root +Cert +notAfter) +: +(?P<value>[^\r\n]+)$'
        )

        # Max concurrent calls            :  16
        # Listen calls                    :  1
        # Active calls                    :  0
        # KeepAlive Timeout               :  600
        # Number of created calls         :  1
        # Number of bad calls             :  0
        # Max gNMI::Get concurrent        :  12
        # Max grpc message size           :  25165824
        # gNMI Synchronous calls          :  0
        # gNMI Synchronous errors         :  0
        # gNMI Adapter errors             :  0
        # gNMI Dtx errors                 :  0
        p3 = re.compile(
            r'^(?P<label>Max +concurrent +calls|Listen +calls|'
            r'Active +calls|KeepAlive +Timeout|Number +of +created +calls|'
            r'Number +of +bad +calls|Max +gNMI::Get +concurrent|'
            r'Max +grpc +message +size|gNMI +Synchronous +calls|'
            r'gNMI +Synchronous +errors|gNMI +Adapter +errors|'
            r'gNMI +Dtx +errors) +: +(?P<value>\d+)$'
        )

        # Subscription stream/once/poll   :  0/0/0
        p4 = re.compile(
            r'^Subscription +stream/once/poll +: +'
            r'(?P<stream>\d+)/(?P<once>\d+)/(?P<poll>\d+)$'
        )

        # Mar 13 19:05:24 2020 GMT
        # Nov 20 19:05:24 2033 GMT
        p5 = re.compile(
            r'^(?P<date>[A-Z][a-z]{2} +\d{1,2} +\d{2}:\d{2}:\d{2} '
            r'\d{4} +GMT)$'
        )

        numeric_fields = {
            'Max concurrent calls': 'max_concurrent_calls',
            'Listen calls': 'listen_calls',
            'Active calls': 'active_calls',
            'KeepAlive Timeout': 'keepalive_timeout',
            'Number of created calls': 'number_of_created_calls',
            'Number of bad calls': 'number_of_bad_calls',
            'Max gNMI::Get concurrent': 'max_gnmi_get_concurrent',
            'Max grpc message size': 'max_grpc_message_size',
            'gNMI Synchronous calls': 'gnmi_synchronous_calls',
            'gNMI Synchronous errors': 'gnmi_synchronous_errors',
            'gNMI Adapter errors': 'gnmi_adapter_errors',
            'gNMI Dtx errors': 'gnmi_dtx_errors',
        }

        for line in output.splitlines():
            line = line.strip()
            if not line:
                continue

            # gRPC Endpoint
            m = p1.match(line)
            if m:
                current_endpoint = None
                current_certificate_field = None
                continue

            # Vrf            : management
            # Server address : [::]:50051
            # Cert notBefore : Mar 13 19:05:24 2020 GMT
            # Cert notAfter  : Nov 20 19:05:24 2033 GMT
            # Client Root Cert notBefore : n/a
            # Client Root Cert notAfter  : n/a
            m = p2.match(line)
            if m:
                groups = m.groupdict()
                label = ' '.join(groups['label'].split())
                value = groups['value'].strip()

                if label == 'Vrf':
                    current_endpoint = ret_dict.setdefault(
                        'grpc_endpoint', {}
                    ).setdefault(value, {})
                    current_certificate_field = None
                elif current_endpoint is not None:
                    if label == 'Server address':
                        current_endpoint['server_address'] = value
                        current_certificate_field = None
                    elif label == 'Cert notBefore':
                        certificate_dict = current_endpoint.setdefault(
                            'certificate', {}
                        )
                        certificate_dict['not_before'] = value
                        current_certificate_field = 'not_before'
                    elif label == 'Cert notAfter':
                        certificate_dict = current_endpoint.setdefault(
                            'certificate', {}
                        )
                        certificate_dict['not_after'] = value
                        current_certificate_field = 'not_after'
                    elif label == 'Client Root Cert notBefore':
                        certificate_dict = current_endpoint.setdefault(
                            'client_root_certificate', {}
                        )
                        certificate_dict['not_before'] = value
                        current_certificate_field = None
                    elif label == 'Client Root Cert notAfter':
                        certificate_dict = current_endpoint.setdefault(
                            'client_root_certificate', {}
                        )
                        certificate_dict['not_after'] = value
                        current_certificate_field = None
                continue

            # Max concurrent calls            :  16
            # Listen calls                    :  1
            # Active calls                    :  0
            # KeepAlive Timeout               :  600
            # Number of created calls         :  1
            # Number of bad calls             :  0
            # Max gNMI::Get concurrent        :  12
            # Max grpc message size           :  25165824
            # gNMI Synchronous calls          :  0
            # gNMI Synchronous errors         :  0
            # gNMI Adapter errors             :  0
            # gNMI Dtx errors                 :  0
            m = p3.match(line)
            if m and current_endpoint is not None:
                groups = m.groupdict()
                label = ' '.join(groups['label'].split())
                statistics_dict = current_endpoint.setdefault(
                    'statistics', {}
                )
                statistics_dict[numeric_fields[label]] = int(groups['value'])
                current_certificate_field = None
                continue

            # Subscription stream/once/poll   :  0/0/0
            m = p4.match(line)
            if m and current_endpoint is not None:
                groups = m.groupdict()
                statistics_dict = current_endpoint.setdefault(
                    'statistics', {}
                )
                statistics_dict['subscription'] = {
                    'stream': int(groups['stream']),
                    'once': int(groups['once']),
                    'poll': int(groups['poll']),
                }
                current_certificate_field = None
                continue

            # Mar 13 19:05:24 2020 GMT
            # Nov 20 19:05:24 2033 GMT
            m = p5.match(line)
            if m and current_endpoint is not None and current_certificate_field:
                groups = m.groupdict()
                certificate_dict = current_endpoint.setdefault(
                    'certificate', {}
                )
                certificate_dict[current_certificate_field] = groups['date']
                continue

        return ret_dict
