"""NXOS parser for show fips status."""

import re

from genie.metaparser import MetaParser


class ShowFipsStatusSchema(MetaParser):
    """Schema for show fips status."""

    schema = {
        'fips_status': str,
        'switch_mode': str,
    }


class ShowFipsStatus(ShowFipsStatusSchema):
    """Parser for show fips status."""

    cli_command = 'show fips status'

    def cli(self, output=None):
        if output is None:
            output = self.device.execute(self.cli_command)

        parsed_dict = {}

        # FIPS Status: disabled
        p1 = re.compile(r'^FIPS +Status: +(?P<fips_status>\S+)$')

        # Switch Mode: NON FIPS
        p2 = re.compile(r'^Switch +Mode: +(?P<switch_mode>[^\r\n]+)$')

        for line in output.splitlines():
            line = line.strip()
            if not line:
                continue

            # FIPS Status: disabled
            match = p1.match(line)
            if match:
                groups = match.groupdict()
                parsed_dict['fips_status'] = groups['fips_status']
                continue

            # Switch Mode: NON FIPS
            match = p2.match(line)
            if match:
                groups = match.groupdict()
                parsed_dict['switch_mode'] = groups['switch_mode']
                continue

        return parsed_dict
