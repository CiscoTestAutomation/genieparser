"""NX-OS parser for the ``show dockerbox status`` command."""

# Python
import re

# Metaparser
from genie.metaparser import MetaParser


class ShowDockerboxStatusSchema(MetaParser):
    """Schema for ``show dockerbox status``."""

    schema = {
        'docker_service_status': {
            'timestamp': str,
            'service': str,
            'status': str,
        },
        'dockerbox_status': str,
    }


class ShowDockerboxStatus(ShowDockerboxStatusSchema):
    """Parser for ``show dockerbox status``."""

    cli_command = 'show dockerbox status'

    def cli(self, command, output=None, **kwargs):
        if output is None:
            output = self.device.execute(command)

        ret_dict = {}

        # Docker Service Status: 2026-09-18 02:54:33 [DOCKER] RUNNING
        p1 = re.compile(
            r'^Docker +Service +Status: +'
            r'(?P<timestamp>\d{4}-\d{2}-\d{2} +\d{2}:\d{2}:\d{2}) +'
            r'\[(?P<service>[^\]]+)\] +(?P<status>\S+)$'
        )

        # Dockerbox Status: active
        p2 = re.compile(r'^Dockerbox +Status: +(?P<status>\S+)$')

        for line in output.splitlines():
            line = line.strip()
            if not line:
                continue

            # Docker Service Status: 2026-09-18 02:54:33 [DOCKER] RUNNING
            m = p1.match(line)
            if m:
                groups = m.groupdict()
                ret_dict['docker_service_status'] = {
                    'timestamp': groups['timestamp'],
                    'service': groups['service'],
                    'status': groups['status'],
                }
                continue

            # Dockerbox Status: active
            m = p2.match(line)
            if m:
                groups = m.groupdict()
                ret_dict['dockerbox_status'] = groups['status']
                continue

        return ret_dict
