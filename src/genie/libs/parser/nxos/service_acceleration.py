"""NX-OS Hypershield agent operational parsers.

Supported commands:
    * service system hypershield connect session ./agwctl show_dpu
    * service system hypershield connect session ./agwctl policies show
"""

import re

from genie.metaparser import MetaParser
from genie.metaparser.util.schemaengine import Any, ListOf, Optional, Or

class ServiceAccelerationAgentDpuHealthSchema(MetaParser):
    """Schema for:

    * service system hypershield connect session ./agwctl show_dpu
    """

    schema = {
        "dpus": {
            Any(): {
                "healthy": bool,
                "policy_sync": Or(bool, str),
                "uid": str,
                "hardware": str,
                "agent": str,
                "datapath": str,
                "last_ping": str,
                "dpu_reboot": int,
                "last_dpu_reboot_time": str,
                "dp_crash": int,
                "last_dp_crash_time": str,
                "last_fwa_crash_time": str,
                "dpu_reconnects": int,
            }
        }
    }

class ServiceAccelerationAgentDpuHealth(
    ServiceAccelerationAgentDpuHealthSchema
):
    """service system hypershield connect session ./agwctl show_dpu.

    policySync can be a boolean or a state with desired/installed/pending
    counts on newer agents. Preserve the latter verbatim.
    """

    cli_command = (
        "service system hypershield connect session " "./agwctl show_dpu"
    )

    def cli(self, output=None):
        if output is None:
            output = self.device.execute(self.cli_command)
        result = {}
        # 0s true 1 192.0.2.1 elba 10.1.0 1.165.0 4 2000-01-01T00:00:04Z 0
        # 0001-01-01T00:00:00Z 0001-01-01T00:00:00Z 1 applying (desired=201
        # installed=201 pending=0)
        p_row = re.compile(
            r"^(?P<last_ping>\S+) +(?P<healthy>true|false) +(?P<dpu>\d+) +(?P<uid>\S+) +(?P<hardware>\S+) +(?P<agent>\S+) +(?P<datapath>\S+) +(?P<dpu_reboot>\d+) +(?P<last_dpu_reboot_time>\S+) +(?P<dp_crash>\d+) +(?P<last_dp_crash_time>\S+) +(?P<last_fwa_crash_time>\S+) +(?P<dpu_reconnects>\d+) +(?P<policy_sync>.+)$"
        )
        for line in output.splitlines():
            # 0s true 1 192.0.2.1 elba 10.1.0 1.165.0 4 2000-01-01T00:00:04Z 0
            # 0001-01-01T00:00:00Z 0001-01-01T00:00:00Z 1 applying (desired=201
            # installed=201 pending=0)
            match = p_row.match(line.strip())
            if match:
                row = match.groupdict()
                dpu = row.pop("dpu")
                row["healthy"] = row["healthy"] == "true"
                if row["policy_sync"] in ("true", "false"):
                    row["policy_sync"] = row["policy_sync"] == "true"
                for key in ("dpu_reboot", "dp_crash", "dpu_reconnects"):
                    row[key] = int(row[key])
                result.setdefault("dpus", {})[dpu] = row
        return result

class ServiceAccelerationAgentPoliciesSchema(MetaParser):
    """Schema for:

    * service system hypershield connect session ./agwctl policies show
    """

    selector = {
        Optional("cidrs"): ListOf(str),
        Optional("vrf"): str,
        Optional("vlan"): str,
        Optional("protocols"): ListOf(str),
        Optional("ports"): ListOf(str),
    }
    schema = {
        "policies": {
            Any(): {
                "rules": ListOf(
                    {
                        "rule_number": int,
                        Optional("action"): str,
                        Optional("rule_name"): str,
                        Optional("source"): selector,
                        Optional("destination"): selector,
                    }
                ),
                Optional("total_rules"): int,
            }
        },
        Optional("total_policies"): int,
    }

class ServiceAccelerationAgentPolicies(ServiceAccelerationAgentPoliciesSchema):
    """service system hypershield connect session ./agwctl policies show."""

    cli_command = (
        "service system hypershield connect session " "./agwctl policies show"
    )

    def cli(self, output=None):
        if output is None:
            output = self.device.execute(self.cli_command)
        result = {}
        policy = None
        rule = None
        selector = None
        # Policy: SmartSwitchNetworkPolicy/default/permit-policy
        p_policy = re.compile(r"^Policy: +(?P<name>.+)$")
        # ║  Total Policies: 89                                           ║
        p_count = re.compile(r"^[║ ]*Total +Policies: +(?P<count>\d+)")
        # Total Rules:    2
        p_rules = re.compile(r"^Total +Rules: +(?P<count>\d+)$")
        # ┌─ Rule 1 ─────────────────────────────────────────────────────
        p_rule = re.compile(r"^┌─ +Rule +(?P<number>\d+)")
        # │ Action:      Allow
        p_field = re.compile(
            r"^│ *(?P<key>Action|Rule Name|Source|Destination): *(?P<value>.*)$"
        )
        # │   • Protocol: POLICY_PROTOCOL_TCP
        p_selector = re.compile(
            r"^│ *• *(?P<key>CIDR|VRF|VLAN|Protocol|Port): *(?P<value>.+)$"
        )
        # No policies
        p_empty = re.compile(r"^No +policies\s*$", re.I)
        for line in output.splitlines():
            line = line.strip()
            # No policies
            if p_empty.match(line):
                result.setdefault("policies", {})
                continue
            # ║  Total Policies: 89                                           ║
            match = p_count.match(line)
            if match:
                result["total_policies"] = int(match["count"])
                if int(match["count"]) == 0:
                    result.setdefault("policies", {})
                continue
            # Policy: SmartSwitchNetworkPolicy/default/permit-policy
            match = p_policy.match(line)
            if match:
                policy = result.setdefault("policies", {}).setdefault(
                    match["name"], {"rules": []}
                )
                rule = selector = None
                continue
            # Total Rules:    2
            match = p_rules.match(line)
            if match and policy is not None:
                policy["total_rules"] = int(match["count"])
                continue
            # ┌─ Rule 1 ─────────────────────────────────────────────────────
            match = p_rule.match(line)
            if match and policy is not None:
                rule = {"rule_number": int(match["number"])}
                policy["rules"].append(rule)
                selector = None
                continue
            # │ Action:      Allow
            match = p_field.match(line)
            if match and rule is not None:
                key = match["key"]
                if key in ("Source", "Destination"):
                    selector = rule.setdefault(key.lower(), {})
                else:
                    rule[key.lower().replace(" ", "_")] = match["value"]
                continue
            # │   • Protocol: POLICY_PROTOCOL_TCP
            match = p_selector.match(line)
            if match and selector is not None:
                key = {
                    "CIDR": "cidrs",
                    "Protocol": "protocols",
                    "Port": "ports",
                }.get(match["key"])
                if key:
                    selector.setdefault(key, []).append(match["value"])
                else:
                    selector[match["key"].lower()] = match["value"]
        return result if "policies" in result else {}
