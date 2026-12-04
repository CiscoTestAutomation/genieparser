expected_output = {
    'images': {
        'nxos': {
            'image_type': 'Development',
            'signer_information': {
                'common_name': 'CiscoSystems',
                'organization_unit': 'Nexus9k',
                'organization_name': 'CiscoSystems',
            },
            'certificate_serial_number': '6A577E48',
            'hash_algorithm': 'SHA512',
            'signature_algorithm': '2048-bit RSA',
            'key_version': 'A',
            'verifier_information': {
                'verifier_name': 'BIOS',
                'verifier_version': '01.10',
            },
        },
        'microloader': {
            'image_type': 'Release',
            'signer_information': {
                'common_name': 'CiscoSystems',
                'organization_unit': 'Nexus9k',
                'organization_name': 'CiscoSystems',
            },
            'certificate_serial_number': '8aac8a93296c9910d4a4474853d66cb1',
            'hash_algorithm': 'HMAC-SHA256',
            'verifier_information': {
                'verifier_name': 'Hardware Anchor',
                'verifier_version': 'F01286R21.05a95e01a2024-10-16',
            },
        },
    },
}
