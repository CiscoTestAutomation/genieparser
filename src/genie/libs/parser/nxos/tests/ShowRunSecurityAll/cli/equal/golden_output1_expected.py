expected_output = {
    'security_config': {
        'version': {
            'nxos': '10.7(1)',
            'bios': '05.54',
        },
        'features': {
            'ssh': {
                'enabled': True,
            },
            'nxapi': {
                'enabled': True,
            },
            'bash-shell': {
                'enabled': True,
            },
            'scp-server': {
                'enabled': True,
            },
        },
        'password': {
            'strength_check': True,
            'recovery': True,
            'secure_mode': True,
            'prompt_username': False,
        },
        'users': {
            'test_admin': {
                'password': {
                    'encryption_type': 5,
                    'hash': (
                        '$5$syntheticadmin$'
                        '0000000000000000000000000000000000000000000'
                    ),
                },
                'roles': ['network-admin'],
                'shelltype': 'vsh',
            },
            'test_md5_aes': {
                'password': {
                    'encryption_type': 5,
                    'hash': (
                        '$5$syntheticmd5$'
                        '1111111111111111111111111111111111111111111'
                    ),
                },
                'roles': ['network-admin'],
                'shelltype': 'vsh',
                'passphrase': {
                    'lifetime': 99999,
                    'warntime': 14,
                    'gracetime': 3,
                },
            },
            'test_sha512_des': {
                'password': {
                    'encryption_type': 5,
                    'hash': (
                        '$5$syntheticsha512$'
                        '2222222222222222222222222222222222222222222'
                    ),
                },
                'roles': ['network-admin'],
                'shelltype': 'vsh',
                'passphrase': {
                    'lifetime': 99999,
                    'warntime': 14,
                    'gracetime': 3,
                },
            },
        },
        'ssh': {
            'keys': {
                'rsa': {
                    'enabled': True,
                    'bits': 1024,
                },
                'dsa': {
                    'enabled': False,
                },
                'ecdsa': {
                    'enabled': False,
                },
            },
            'login_gracetime': 120,
            'login_attempts': 3,
            'cipher_mode_weak': False,
            'kexalgos': {
                'disabled': [
                    'all',
                    'sntrup761x25519-sha512',
                    'mlkem768x25519-sha256',
                    'mlkem512-sha256',
                    'mlkem768-sha256',
                    'mlkem1024-sha384',
                    'mlkem768nistp256-sha256',
                    'mlkem1024nistp384-sha384',
                ],
                'enabled': [
                    'curve25519-sha256',
                    'curve25519-sha256@libssh.org',
                    'ecdh-sha2-nistp256',
                    'ecdh-sha2-nistp384',
                    'ecdh-sha2-nistp521',
                    'diffie-hellman-group16-sha512',
                    'diffie-hellman-group14-sha1',
                    'diffie-hellman-group14-sha256',
                ],
            },
            'ciphers': {
                'disabled': ['all', 'aes192-ctr', 'aes128-cbc', 'aes192-cbc', 'aes256-cbc'],
                'enabled': [
                    'aes128-ctr',
                    'aes256-ctr',
                    'aes256-gcm@openssh.com',
                    'aes128-gcm@openssh.com',
                    'chacha20-poly1305@openssh.com',
                ],
            },
            'macs': {
                'disabled': ['all'],
                'enabled': [
                    'hmac-sha2-256-etm@openssh.com',
                    'hmac-sha2-512-etm@openssh.com',
                    'hmac-sha1-etm@openssh.com',
                    'hmac-sha2-256',
                    'hmac-sha2-512',
                    'hmac-sha1',
                ],
            },
            'keytypes': {
                'disabled': ['all', 'ssh-dss'],
                'enabled': [
                    'ecdsa-sha2-nistp521-cert-v01@openssh.com',
                    'ecdsa-sha2-nistp384-cert-v01@openssh.com',
                    'ecdsa-sha2-nistp256-cert-v01@openssh.com',
                    'rsa-sha2-512-cert-v01@openssh.com',
                    'rsa-sha2-256-cert-v01@openssh.com',
                    'ssh-rsa-cert-v01@openssh.com',
                    'ecdsa-sha2-nistp256',
                    'ecdsa-sha2-nistp384',
                    'ecdsa-sha2-nistp521',
                    'rsa-sha2-512',
                    'rsa-sha2-256',
                    'ssh-rsa',
                ],
            },
        },
        'banners': {
            'motd': {
                'delimiter': '#',
                'message': 'User Access Verification',
            },
            'exec': {
                'delimiter': '#',
            },
        },
        'telnet': {
            'login_attempts': 3,
        },
        'userpassphrase': {
            'min_length': 8,
            'max_length': 127,
            'default_warntime': 14,
            'default_gracetime': 3,
            'default_lifetime': 99999,
        },
        'nxapi': {
            'http_port': 80,
            'https_port': 443,
            'ssl': {
                'ciphers': ['weak'],
                'protocols': ['TLSv1'],
            },
            'client_certificate_authentication': False,
            'idle_timeout': 10,
        },
    },
}
