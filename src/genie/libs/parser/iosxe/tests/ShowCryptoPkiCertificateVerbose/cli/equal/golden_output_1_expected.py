expected_output = {
    'certificates': {
        'router_self_signed_certificate': {
            'status': 'Available',
            'serial': '04',
            'usage': 'General Purpose',
            'issuer': {
                'hostname': 'router.example.com',
                'common_name': 'Self',
            },
            'subject': {
                'name': 'router.example.com',
                'serial_number': 'TST0000A0AA',
                'hostname': 'router.example.com',
                'common_name': 'Self',
            },
            'validity_date': {
                'start_date': '22:11:56 IST Nov 9 2026',
                'end_date': '22:11:56 IST Nov 8 2036',
            },
            'subject_key_info': {
                'key_algorithm': 'rsaEncryption',
                'key_length': '2048',
            },
            'signature_algorithm': 'SHA512 with RSA Encryption',
            'fingerprint_md5': '00112233 44556677 8899AABB CCDDEEFF',
            'fingerprint_sha1': '00112233 44556677 8899AABB CCDDEEFF 00112233',
            'subject_key_id': '11223344 55667788 99AABBCC DDEEFF00 11223344',
            'ca_flag': 'TRUE',
            'authority_key_id': '11223344 55667788 99AABBCC DDEEFF00 11223344',
            'cert_install_time': '22:11:56 IST Nov 9 2026',
            'trustpoints': 'Self',
        },
    },
}
