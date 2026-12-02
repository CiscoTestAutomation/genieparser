"""NXOS parser for show system mode."""

import re

from genie.metaparser import MetaParser


class ShowSystemModeSchema(MetaParser):
    """Schema for show system mode."""

    schema = {
        'system_mode': str,
    }


class ShowSystemMode(ShowSystemModeSchema):
    """Parser for show system mode."""

    cli_command = 'show system mode'

    def cli(self, output=None):
        if output is None:
            output = self.device.execute(self.cli_command)

        parsed_dict = {}

        # System Mode: Normal
        p1 = re.compile(r'^System +Mode: +(?P<system_mode>[^\r\n]+)$')

        for line in output.splitlines():
            line = line.strip()
            if not line:
                continue

            # System Mode: Normal
            match = p1.match(line)
            if match:
                groups = match.groupdict()
                parsed_dict['system_mode'] = groups['system_mode']
                continue

        return parsed_dict
