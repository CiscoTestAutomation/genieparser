"""show_security.py

NXOS parser for the following show commands:
    * show run security all
    * show running-config | include idle
"""

import re

from genie.metaparser import MetaParser
from genie.metaparser.util.schemaengine import Any, ListOf, Optional


class ShowRunSecurityAllSchema(MetaParser):
    """Schema for show run security all and
    show running-config | include idle
    """

    schema = {
        'security_config': {
            Optional('version'): {
                'nxos': str,
                'bios': str,
            },
            Optional('features'): {
                Any(): {
                    'enabled': bool,
                },
            },
            Optional('password'): {
                Optional('strength_check'): bool,
                Optional('recovery'): bool,
                Optional('secure_mode'): bool,
                Optional('prompt_username'): bool,
            },
            Optional('users'): {
                Any(): {
                    Optional('password'): {
                        'encryption_type': int,
                        'hash': str,
                    },
                    Optional('roles'): ListOf(str),
                    Optional('shelltype'): str,
                    Optional('passphrase'): {
                        'lifetime': int,
                        'warntime': int,
                        'gracetime': int,
                    },
                },
            },
            Optional('ssh'): {
                Optional('keys'): {
                    Any(): {
                        'enabled': bool,
                        Optional('bits'): int,
                    },
                },
                Optional('login_gracetime'): int,
                Optional('login_attempts'): int,
                Optional('idle_timeout'): int,
                Optional('cipher_mode_weak'): bool,
                Optional('ciphers'): {
                    Optional('enabled'): ListOf(str),
                    Optional('disabled'): ListOf(str),
                },
                Optional('macs'): {
                    Optional('enabled'): ListOf(str),
                    Optional('disabled'): ListOf(str),
                },
                Optional('kexalgos'): {
                    Optional('enabled'): ListOf(str),
                    Optional('disabled'): ListOf(str),
                },
                Optional('keytypes'): {
                    Optional('enabled'): ListOf(str),
                    Optional('disabled'): ListOf(str),
                },
            },
            Optional('banners'): {
                Any(): {
                    'delimiter': str,
                    Optional('message'): str,
                },
            },
            Optional('telnet'): {
                'login_attempts': int,
            },
            Optional('userpassphrase'): {
                Optional('min_length'): int,
                Optional('max_length'): int,
                Optional('default_warntime'): int,
                Optional('default_gracetime'): int,
                Optional('default_lifetime'): int,
            },
            Optional('nxapi'): {
                Optional('http_port'): int,
                Optional('https_port'): int,
                Optional('ssl'): {
                    Optional('ciphers'): ListOf(str),
                    Optional('protocols'): ListOf(str),
                },
                Optional('client_certificate_authentication'): bool,
                Optional('idle_timeout'): int,
            },
        },
    }


class ShowRunSecurityAll(ShowRunSecurityAllSchema):
    """Parser for show run security all and
    show running-config | include idle
    """

    cli_command = [
        'show run security all',
        'show running-config | include idle',
    ]

    def cli(self, command, output=None, **kwargs):
        if output is None:
            output = self.device.execute(command)

        ret_dict = {}
        current_banner = None
        banner_delimiter = None

        # !Command: show running-config security all
        # !Running configuration last done at: Wed Sep 16 10:56:04 2026
        # !Time: Wed Sep 16 12:00:01 2026
        p1 = re.compile(r'^!(?:Command:|Running +configuration +last +done +at:|Time:)[^\r\n]*$')

        # version 10.7(1) Bios:version 05.54
        p2 = re.compile(r'^version +(?P<nxos>\S+) +Bios:version +(?P<bios>\S+)$')

        # feature ssh
        p3 = re.compile(r'^(?P<no>no +)?feature +(?P<feature>\S+)$')

        # username test_admin password 5 $5$testsalt$synthetic role network-admin
        p4 = re.compile(r'^username +(?P<username>\S+) +password +(?P<encryption_type>\d+) +(?P<password>\S+) +role +(?P<role>\S+)$')

        # username admin shelltype vsh
        p5 = re.compile(r'^username +(?P<username>\S+) +shelltype +(?P<shelltype>\S+)$')

        # username v3_md5_aes passphrase  lifetime 99999 warntime 14 gracetime 3
        p6 = re.compile(r'^username +(?P<username>\S+) +passphrase +lifetime +(?P<lifetime>\d+) +warntime +(?P<warntime>\d+) +gracetime +(?P<gracetime>\d+)$')

        # password strength-check
        # service password-recovery
        # password secure-mode
        # no password prompt username
        p7 = re.compile(r'^(?P<no>no +)?(?P<name>password +strength-check|service +password-recovery|password +secure-mode|password +prompt +username)$')

        # ssh key rsa 1024
        # no ssh key dsa
        p8 = re.compile(r'^(?P<no>no +)?ssh +key +(?P<key_type>\S+)(?: +(?P<bits>\d+))?$')

        # ssh login-gracetime 120
        # ssh login-attempts 3
        p9 = re.compile(r'^ssh +login-(?P<name>gracetime|attempts) +(?P<value>\d+)$')

        # no ssh cipher-mode weak
        p10 = re.compile(r'^(?P<no>no +)?ssh +cipher-mode +(?P<mode>\S+)$')

        # ssh ciphers aes128-ctr
        # no ssh ciphers aes192-ctr
        # ssh macs hmac-sha2-256-etm@openssh.com
        # ssh kexalgos curve25519-sha256
        # ssh keytypes ecdsa-sha2-nistp521-cert-v01@openssh.com
        p11 = re.compile(r'^(?P<no>no +)?ssh +(?P<category>ciphers|macs|kexalgos|keytypes) +(?P<value>\S+)$')

        # banner motd #User Access Verification
        # banner exec #
        p12 = re.compile(r'^banner +(?P<banner>\S+) +(?P<delimiter>\S)(?P<message>[^\r\n]*)$')

        # telnet login-attempts 3
        p13 = re.compile(r'^telnet +login-attempts +(?P<login_attempts>\d+)$')

        # userpassphrase min-length 8 max-length 127
        p14 = re.compile(r'^userpassphrase +min-length +(?P<min_length>\d+) +max-length +(?P<max_length>\d+)$')

        # userpassphrase default-warntime 14
        # userpassphrase default-gracetime 3
        # userpassphrase default-lifetime 99999
        p15 = re.compile(r'^userpassphrase +(?P<name>default-warntime|default-gracetime|default-lifetime) +(?P<value>\d+)$')

        # nxapi http port 80
        # nxapi https port 443
        p16 = re.compile(r'^nxapi +(?P<protocol>http|https) +port +(?P<port>\d+)$')

        # nxapi ssl ciphers weak
        # nxapi ssl protocols TLSv1
        p17 = re.compile(r'^nxapi +ssl +(?P<name>ciphers|protocols) +(?P<value>\S+)$')

        # no nxapi client certificate authentication
        p18 = re.compile(r'^(?P<no>no +)?nxapi +client +certificate +authentication$')

        # nxapi idle-timeout 10
        p19 = re.compile(r'^nxapi +idle-timeout +(?P<idle_timeout>\d+)$')

        # ssh idle-timeout 30
        p20 = re.compile(r'^ssh +idle-timeout +(?P<idle_timeout>\d+)$')

        for line in output.splitlines():
            line = line.strip()
            if not line:
                continue

            if current_banner is not None:
                if line == banner_delimiter:
                    current_banner = None
                    banner_delimiter = None
                    continue

                banner_dict = ret_dict.setdefault('security_config', {}) \
                    .setdefault('banners', {}) \
                    .setdefault(current_banner, {'delimiter': banner_delimiter})
                if 'message' in banner_dict:
                    banner_dict['message'] += '\n{line}'.format(line=line)
                else:
                    banner_dict['message'] = line
                continue

            # !Command: show running-config security all
            # !Running configuration last done at: Wed Sep 16 10:56:04 2026
            # !Time: Wed Sep 16 12:00:01 2026
            m = p1.match(line)
            if m:
                continue

            # version 10.7(1) Bios:version 05.54
            m = p2.match(line)
            if m:
                groups = m.groupdict()
                security_dict = ret_dict.setdefault('security_config', {})
                security_dict['version'] = {
                    'nxos': groups['nxos'],
                    'bios': groups['bios'],
                }
                continue

            # feature ssh
            m = p3.match(line)
            if m:
                groups = m.groupdict()
                feature_dict = ret_dict.setdefault('security_config', {}) \
                    .setdefault('features', {}) \
                    .setdefault(groups['feature'], {})
                feature_dict['enabled'] = groups['no'] is None
                continue

            # username test_admin password 5 $5$testsalt$synthetic role network-admin
            m = p4.match(line)
            if m:
                groups = m.groupdict()
                user_dict = ret_dict.setdefault('security_config', {}) \
                    .setdefault('users', {}) \
                    .setdefault(groups['username'], {})
                user_dict['password'] = {
                    'encryption_type': int(groups['encryption_type']),
                    'hash': groups['password'],
                }
                role_list = user_dict.setdefault('roles', [])
                if groups['role'] not in role_list:
                    role_list.append(groups['role'])
                continue

            # username admin shelltype vsh
            m = p5.match(line)
            if m:
                groups = m.groupdict()
                user_dict = ret_dict.setdefault('security_config', {}) \
                    .setdefault('users', {}) \
                    .setdefault(groups['username'], {})
                user_dict['shelltype'] = groups['shelltype']
                continue

            # username v3_md5_aes passphrase  lifetime 99999 warntime 14 gracetime 3
            m = p6.match(line)
            if m:
                groups = m.groupdict()
                user_dict = ret_dict.setdefault('security_config', {}) \
                    .setdefault('users', {}) \
                    .setdefault(groups['username'], {})
                user_dict['passphrase'] = {
                    'lifetime': int(groups['lifetime']),
                    'warntime': int(groups['warntime']),
                    'gracetime': int(groups['gracetime']),
                }
                continue

            # password strength-check
            # service password-recovery
            # password secure-mode
            # no password prompt username
            m = p7.match(line)
            if m:
                groups = m.groupdict()
                key_map = {
                    'password strength-check': 'strength_check',
                    'service password-recovery': 'recovery',
                    'password secure-mode': 'secure_mode',
                    'password prompt username': 'prompt_username',
                }
                password_dict = ret_dict.setdefault('security_config', {}) \
                    .setdefault('password', {})
                password_dict[key_map[groups['name']]] = groups['no'] is None
                continue

            # ssh key rsa 1024
            # no ssh key dsa
            m = p8.match(line)
            if m:
                groups = m.groupdict()
                key_dict = ret_dict.setdefault('security_config', {}) \
                    .setdefault('ssh', {}) \
                    .setdefault('keys', {}) \
                    .setdefault(groups['key_type'], {})
                key_dict['enabled'] = groups['no'] is None
                if groups['bits']:
                    key_dict['bits'] = int(groups['bits'])
                continue

            # ssh login-gracetime 120
            # ssh login-attempts 3
            m = p9.match(line)
            if m:
                groups = m.groupdict()
                ssh_dict = ret_dict.setdefault('security_config', {}) \
                    .setdefault('ssh', {})
                key = 'login_{name}'.format(name=groups['name'])
                ssh_dict[key] = int(groups['value'])
                continue

            # no ssh cipher-mode weak
            m = p10.match(line)
            if m:
                groups = m.groupdict()
                ssh_dict = ret_dict.setdefault('security_config', {}) \
                    .setdefault('ssh', {})
                key = 'cipher_mode_{mode}'.format(
                    mode=groups['mode'].replace('-', '_'))
                ssh_dict[key] = groups['no'] is None
                continue

            # ssh ciphers aes128-ctr
            # no ssh ciphers aes192-ctr
            # ssh macs hmac-sha2-256-etm@openssh.com
            # ssh kexalgos curve25519-sha256
            # ssh keytypes ecdsa-sha2-nistp521-cert-v01@openssh.com
            m = p11.match(line)
            if m:
                groups = m.groupdict()
                state = 'enabled' if groups['no'] is None else 'disabled'
                category_dict = ret_dict.setdefault('security_config', {}) \
                    .setdefault('ssh', {}) \
                    .setdefault(groups['category'], {})
                value_list = category_dict.setdefault(state, [])
                if groups['value'] not in value_list:
                    value_list.append(groups['value'])
                continue

            # banner motd #User Access Verification
            # banner exec #
            m = p12.match(line)
            if m:
                groups = m.groupdict()
                current_banner = groups['banner']
                banner_delimiter = groups['delimiter']
                banner_dict = ret_dict.setdefault('security_config', {}) \
                    .setdefault('banners', {}) \
                    .setdefault(current_banner, {})
                banner_dict['delimiter'] = banner_delimiter
                message = groups['message'].strip()
                if message:
                    banner_dict['message'] = message
                continue

            # telnet login-attempts 3
            m = p13.match(line)
            if m:
                groups = m.groupdict()
                telnet_dict = ret_dict.setdefault('security_config', {}) \
                    .setdefault('telnet', {})
                telnet_dict['login_attempts'] = int(groups['login_attempts'])
                continue

            # userpassphrase min-length 8 max-length 127
            m = p14.match(line)
            if m:
                groups = m.groupdict()
                userpassphrase_dict = ret_dict.setdefault('security_config', {}) \
                    .setdefault('userpassphrase', {})
                userpassphrase_dict.update({
                    'min_length': int(groups['min_length']),
                    'max_length': int(groups['max_length']),
                })
                continue

            # userpassphrase default-warntime 14
            # userpassphrase default-gracetime 3
            # userpassphrase default-lifetime 99999
            m = p15.match(line)
            if m:
                groups = m.groupdict()
                userpassphrase_dict = ret_dict.setdefault('security_config', {}) \
                    .setdefault('userpassphrase', {})
                key = groups['name'].replace('-', '_')
                userpassphrase_dict[key] = int(groups['value'])
                continue

            # nxapi http port 80
            # nxapi https port 443
            m = p16.match(line)
            if m:
                groups = m.groupdict()
                nxapi_dict = ret_dict.setdefault('security_config', {}) \
                    .setdefault('nxapi', {})
                nxapi_dict['{protocol}_port'.format(
                    protocol=groups['protocol'])] = int(groups['port'])
                continue

            # nxapi ssl ciphers weak
            # nxapi ssl protocols TLSv1
            m = p17.match(line)
            if m:
                groups = m.groupdict()
                ssl_dict = ret_dict.setdefault('security_config', {}) \
                    .setdefault('nxapi', {}) \
                    .setdefault('ssl', {})
                value_list = ssl_dict.setdefault(groups['name'], [])
                if groups['value'] not in value_list:
                    value_list.append(groups['value'])
                continue

            # no nxapi client certificate authentication
            m = p18.match(line)
            if m:
                groups = m.groupdict()
                nxapi_dict = ret_dict.setdefault('security_config', {}) \
                    .setdefault('nxapi', {})
                nxapi_dict['client_certificate_authentication'] = groups['no'] is None
                continue

            # nxapi idle-timeout 10
            m = p19.match(line)
            if m:
                groups = m.groupdict()
                nxapi_dict = ret_dict.setdefault('security_config', {}) \
                    .setdefault('nxapi', {})
                nxapi_dict['idle_timeout'] = int(groups['idle_timeout'])
                continue

            # ssh idle-timeout 30
            m = p20.match(line)
            if m:
                groups = m.groupdict()
                ssh_dict = ret_dict.setdefault('security_config', {}) \
                    .setdefault('ssh', {})
                ssh_dict['idle_timeout'] = int(groups['idle_timeout'])
                continue

        return ret_dict
