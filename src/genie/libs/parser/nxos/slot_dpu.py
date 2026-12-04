"""Structured slot/DPU SAS summary and HA output on NX-OS."""

import re

from genie.metaparser import MetaParser
from genie.metaparser.util.schemaengine import Any, ListOf, Optional, Or
from genie.libs.parser.utils.common import Common


class SlotDpuFlowSummarySchema(MetaParser):
    schema = {"total_flows": int, Optional("active_policy_id"): int}


class SlotDpuFlowSummary(SlotDpuFlowSummarySchema):
    """Parse flow summaries for these command forms:

    * slot {slot} dpu {dpu} quoted "dpctl show flow --summary"
    * slot {slot} dpu {dpu} dpctl show flow --summary
    """

    cli_command = [
        'slot {slot} dpu {dpu} quoted "dpctl show flow --summary"',
        "slot {slot} dpu {dpu} dpctl show flow --summary",
    ]

    def cli(self, command, slot=None, dpu=None, output=None):
        if output is None:
            output = self.device.execute(command)
        result = {}
        # No. of flow records : 156
        p_flows = re.compile(r"^No\. +of +flow +records *: *(?P<count>\d+)$")
        # P4 active policy ID : 2
        p_policy = re.compile(r"^P4 +active +policy +ID *: *(?P<id>\d+)$")
        for line in output.splitlines():
            # No. of flow records : 156
            match = p_flows.match(line.strip())
            if match:
                result["total_flows"] = int(match["count"])
                continue
            # P4 active policy ID : 2
            match = p_policy.match(line.strip())
            if match:
                result["active_policy_id"] = int(match["id"])
        return result if "total_flows" in result else {}


class SlotDpuHaPeersSchema(MetaParser):
    schema = {
        "ha_enabled": bool,
        Optional("flow_sync_enabled"): bool,
        Optional("peers"): ListOf(
            {
                "peer_ip": str,
                "src_port": int,
                "dst_port": int,
                "state": str,
                "last_request": int,
                "last_response": int,
                "tx_count": int,
                "rx_count": int,
            }
        ),
        Optional("sections"): {Any(): {Any(): Or(str, int)}},
    }


class SlotDpuHaPeers(SlotDpuHaPeersSchema):
    """Parse HA peers for these command forms:

    * slot {slot} dpu {dpu} quoted "dpctl hs ha peers show"
    * slot {slot} dpu {dpu} dpctl hs ha peers show

    Named statistic sections are retained so identically named TX/RX counters
    cannot overwrite each other. Durations retain their displayed units.
    """

    cli_command = [
        'slot {slot} dpu {dpu} quoted "dpctl hs ha peers show"',
        "slot {slot} dpu {dpu} dpctl hs ha peers show",
    ]

    def cli(self, command, slot=None, dpu=None, output=None):
        if output is None:
            output = self.device.execute(command)
        result = {}
        section = None
        heading = None
        # === Bulk Sync Status ===
        p_heading = re.compile(r"^=== +(?P<name>.+?) +===$")
        # --- TX Statistics ---
        p_section = re.compile(r"^--- +(?P<name>.+?) +---$")
        # HA Enabled:              Yes
        p_value = re.compile(r"^(?P<key>[^:]+?): +(?P<value>.+)$")
        # By Aging (sends del)
        # Skipped (Not Idle)
        p_key = re.compile(r"[^a-z0-9]+")
        # 192.0.2.2    28680    28680    UP         16 16 16 15
        p_peer = re.compile(
            r"^(?P<address>[a-fA-F\d:.]+) +(?P<src>\d+) +(?P<dst>\d+) +(?P<state>\S+) +(?P<req>\d+) +(?P<rsp>\d+) +(?P<tx>\d+) +(?P<rx>\d+)$"
        )
        for line in output.splitlines():
            line = line.strip()
            # === Bulk Sync Status ===
            match = p_heading.match(line)
            if match:
                heading = match["name"].lower().replace(" ", "_")
                section = heading
                continue
            # --- TX Statistics ---
            match = p_section.match(line)
            if match and heading:
                section = (
                    heading + "/" + match["name"].lower().replace(" ", "_")
                )
                continue
            # 192.0.2.2    28680    28680    UP         16 16 16 15
            match = p_peer.match(line)
            if match:
                result.setdefault("peers", []).append(
                    {
                        "peer_ip": match["address"],
                        "src_port": int(match["src"]),
                        "dst_port": int(match["dst"]),
                        "state": match["state"],
                        "last_request": int(match["req"]),
                        "last_response": int(match["rsp"]),
                        "tx_count": int(match["tx"]),
                        "rx_count": int(match["rx"]),
                    }
                )
                continue
            # HA Enabled:              Yes
            match = p_value.match(line)
            if match and section:
                # By Aging (sends del)
                # Skipped (Not Idle)
                key = p_key.sub("_", match["key"].lower()).strip("_")
                value = match["value"].strip()
                if key in ("ha_enabled", "flow_sync_enabled"):
                    result[key] = value.lower() == "yes"
                result.setdefault("sections", {}).setdefault(section, {})[
                    key
                ] = (int(value) if value.isdigit() else value)
        return result if "ha_enabled" in result else {}


class SlotDpuFlowsSchema(MetaParser):
    schema = {
        "flows": ListOf(
            {
                "session": int,
                "hash": str,
                "handle": str,
                "src_ip": str,
                "dst_ip": str,
                "protocol": int,
                "src_port": int,
                "dst_port": int,
                "domain": str,
                "domain_id": int,
                "role": str,
                "direction": str,
                "policy_id": int,
                Optional("ha_state_sync"): int,
            }
        ),
        Optional("total_flows"): int,
        Optional("active_policy_id"): int,
    }


class SlotDpuFlows(SlotDpuFlowsSchema):
    """slot {slot} dpu {dpu} quoted "dpctl show flow".

    Preserve session/handle metadata separately from the network flow tuple;
    these values can differ between HA peers.
    """

    cli_command = 'slot {slot} dpu {dpu} quoted "dpctl show flow"'

    def cli(self, command, slot=None, dpu=None, output=None):
        if output is None:
            output = self.device.execute(command)
        result = {}
        # Session Hash32b Handle Src-Ip Dst-Ip Proto Src-Port Dst-Port ...
        p_header = re.compile(
            r"^Session +Hash32b +Handle +Src-Ip +Dst-Ip +Proto +Src-Port +Dst-Port"
        )
        # 9 0xabc 1.12.0.0.1 192.0.2.1 192.0.2.2 6 1000 443 VRF 1 initiator Net
        # 2 1
        p_row = re.compile(
            r"^(?P<session>\d+) +(?P<hash>0x[\da-fA-F]+) +(?P<handle>\S+) +(?P<src>\S+) +(?P<dst>\S+) +(?P<protocol>\d+) +(?P<sport>\d+) +(?P<dport>\d+) +(?P<domain>VRF|VLAN) +(?P<domain_id>\d+) +(?P<role>\S+) +(?P<direction>\S+) +(?P<policy>\d+)(?: +(?P<ha>\d+))?$"
        )
        # P4 active policy ID : 2
        p_policy = re.compile(r"^P4 +active +policy +ID *: *(?P<id>\d+)$")
        # No. of flow records : 156
        p_total = re.compile(r"^No\. +of +flow +records *: *(?P<count>\d+)$")
        for line in output.splitlines():
            line = line.strip()
            # Session Hash32b Handle Src-Ip Dst-Ip Proto Src-Port Dst-Port ...
            if p_header.match(line):
                continue
            # 9 0xabc 1.12.0.0.1 192.0.2.1 192.0.2.2 6 1000 443 VRF 1 initiator
            # Net 2 1
            match = p_row.match(line)
            if match:
                entry = {
                    "session": int(match["session"]),
                    "hash": match["hash"],
                    "handle": match["handle"],
                    "src_ip": match["src"],
                    "dst_ip": match["dst"],
                    "protocol": int(match["protocol"]),
                    "src_port": int(match["sport"]),
                    "dst_port": int(match["dport"]),
                    "domain": match["domain"],
                    "domain_id": int(match["domain_id"]),
                    "role": match["role"],
                    "direction": match["direction"],
                    "policy_id": int(match["policy"]),
                }
                if match["ha"] is not None:
                    entry["ha_state_sync"] = int(match["ha"])
                result.setdefault("flows", []).append(entry)
                continue
            # P4 active policy ID : 2
            match = p_policy.match(line)
            if match:
                result["active_policy_id"] = int(match["id"])
                continue
            # No. of flow records : 156
            match = p_total.match(line)
            if match:
                result["total_flows"] = int(match["count"])
                if int(match["count"]) == 0:
                    result.setdefault("flows", [])
        return result if "flows" in result else {}


class SlotDpuPipelineStatisticsSchema(MetaParser):
    schema = {
        "counters": {Any(): int},
        Optional("sessions"): {Any(): int},
    }


class SlotDpuPipelineStatistics(SlotDpuPipelineStatisticsSchema):
    """slot {slot} dpu {dpu} quoted "dpctl show pipeline statistics datapath-assist"."""

    cli_command = (
        "slot {slot} dpu {dpu} quoted "
        '"dpctl show pipeline statistics datapath-assist"'
    )

    def cli(self, command, slot=None, dpu=None, output=None):
        if output is None:
            output = self.device.execute(command)
        result = {}
        # Current Sessions on worker      1: 6
        p_worker = re.compile(
            r"^Current +Sessions +on +worker +(?P<worker>\d+) *: *(?P<count>\d+)$"
        )
        # Total packets received           : 123663
        p_counter = re.compile(
            r"^(?P<name>[A-Za-z][^:]+?) *: *(?P<count>\d+)$"
        )
        for line in output.splitlines():
            line = line.strip()
            # Current Sessions on worker      1: 6
            match = p_worker.match(line)
            if match:
                result.setdefault("sessions", {})[int(match["worker"])] = int(
                    match["count"]
                )
                continue
            # Total packets received           : 123663
            match = p_counter.match(line)
            if match:
                name = "_".join(match["name"].lower().split())
                result.setdefault("counters", {})[name] = int(match["count"])
        return result if "counters" in result else {}


class SlotDpuPortStatisticsSchema(MetaParser):
    schema = {"ports": {Any(): {"counters": {Any(): int}}}}


class SlotDpuPortStatistics(SlotDpuPortStatisticsSchema):
    """slot {slot} dpu {dpu} quoted "pdsctl show port statistics"."""

    cli_command = 'slot {slot} dpu {dpu} quoted "pdsctl show port statistics"'

    def cli(self, command, slot=None, dpu=None, output=None):
        if output is None:
            output = self.device.execute(command)
        result = {}
        current = None
        # Eth1/1  FRAMES RX OK             6571
        p_port = re.compile(
            r"^(?P<port>[A-Za-z]+[\d/]+) +(?P<field>.+?) +(?P<count>\d+)$"
        )
        #         FRAMES RX ALL            6571
        p_counter = re.compile(
            r"^(?P<field>[A-Z][A-Z0-9 ]+?) +(?P<count>\d+)$"
        )
        for line in output.splitlines():
            line = line.strip()
            # Eth1/1  FRAMES RX OK             6571
            match = p_port.match(line)
            if match:
                port = Common.convert_intf_name(match["port"])
                current = result.setdefault("ports", {}).setdefault(
                    port, {"counters": {}}
                )
            else:
                #         FRAMES RX ALL            6571
                match = p_counter.match(line)
            if match and current is not None:
                current["counters"][
                    "_".join(match["field"].lower().split())
                ] = int(match["count"])
        return result
