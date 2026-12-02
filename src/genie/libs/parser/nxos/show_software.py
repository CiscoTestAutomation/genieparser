''' show_software.py

NXOS parsers for the following show commands:
    * show software authenticity running
'''

# Python
import re

# Metaparser
from genie.metaparser import MetaParser
from genie.metaparser.util.schemaengine import Any, Optional


# ==============================================
# Schema for:
#   * 'show software authenticity running'
# ==============================================
class ShowSoftwareAuthenticityRunningSchema(MetaParser):
    '''Schema for:
        * 'show software authenticity running'
    '''

    schema = {
        'images': {
            Any(): {
                'image_type': str,
                'signer_information': {
                    'common_name': str,
                    'organization_unit': str,
                    'organization_name': str,
                },
                'certificate_serial_number': str,
                'hash_algorithm': str,
                Optional('signature_algorithm'): str,
                Optional('key_version'): str,
                'verifier_information': {
                    'verifier_name': str,
                    'verifier_version': str,
                },
            },
        },
    }


# ==============================================
# Parser for:
#   * 'show software authenticity running'
# ==============================================
class ShowSoftwareAuthenticityRunning(ShowSoftwareAuthenticityRunningSchema):
    '''Parser for:
        * 'show software authenticity running'
    '''

    cli_command = 'show software authenticity running'

    def cli(self, output=None, **kwargs):
        if output is None:
            output = self.device.execute(self.cli_command)

        ret_dict = {}
        image_dict = None

        # NXOS IMAGE
        # MICROLOADER IMAGE
        p1 = re.compile(r'^(?P<image>[A-Z][A-Z0-9 ]+?) +IMAGE$')

        # ------------------------
        p2 = re.compile(r'^-+$')

        # Image type                    : Development
        p3 = re.compile(r'^Image +type +: +(?P<image_type>.+)$')

        # Signer Information
        p4 = re.compile(r'^Signer +Information$')

        # Verifier Information
        p5 = re.compile(r'^Verifier +Information$')

        # Common Name           : CiscoSystems
        # Verifier Name         : BIOS
        p6 = re.compile(r'^(?P<key>Common +Name|Organization +Unit|Organization +Name|Certificate +Serial +Number|Hash +Algorithm|Signature +Algorithm|Key +Version|Verifier +Name|Verifier +Version) +: +(?P<value>.+)$')

        key_map = {
            'Common Name': 'common_name',
            'Organization Unit': 'organization_unit',
            'Organization Name': 'organization_name',
            'Certificate Serial Number': 'certificate_serial_number',
            'Hash Algorithm': 'hash_algorithm',
            'Signature Algorithm': 'signature_algorithm',
            'Key Version': 'key_version',
            'Verifier Name': 'verifier_name',
            'Verifier Version': 'verifier_version',
        }

        for line in output.splitlines():
            line = line.strip()

            if not line:
                continue

            # NXOS IMAGE
            # MICROLOADER IMAGE
            m = p1.match(line)
            if m:
                image = m.groupdict()['image'].lower().replace(' ', '_')
                images_dict = ret_dict.setdefault('images', {})
                image_dict = images_dict.setdefault(image, {})
                continue

            # ------------------------
            m = p2.match(line)
            if m:
                continue

            # Image type                    : Development
            m = p3.match(line)
            if m and image_dict is not None:
                image_dict['image_type'] = m.groupdict()['image_type'].strip()
                continue

            # Signer Information
            m = p4.match(line)
            if m and image_dict is not None:
                image_dict.setdefault('signer_information', {})
                continue

            # Verifier Information
            m = p5.match(line)
            if m and image_dict is not None:
                image_dict.setdefault('verifier_information', {})
                continue

            # Common Name           : CiscoSystems
            # Verifier Name         : BIOS
            m = p6.match(line)
            if m and image_dict is not None:
                group = m.groupdict()
                key = ' '.join(group['key'].split())
                parsed_key = key_map[key]
                value = group['value'].strip()
                if parsed_key in (
                    'common_name', 'organization_unit', 'organization_name'
                ):
                    signer_dict = image_dict.setdefault(
                        'signer_information', {}
                    )
                    signer_dict[parsed_key] = value
                elif parsed_key in ('verifier_name', 'verifier_version'):
                    verifier_dict = image_dict.setdefault(
                        'verifier_information', {}
                    )
                    verifier_dict[parsed_key] = value
                else:
                    image_dict[parsed_key] = value
                continue

        return ret_dict
