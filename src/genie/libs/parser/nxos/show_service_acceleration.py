"""NX-OS service acceleration operational parsers.

Supported commands:
    * show service-acceleration status
    * show service-acceleration status detail
    * show service-acceleration status details
    * show service-acceleration high-availability status
    * show system internal service-acceleration agent status
    * show consistency-checker service-acceleration vrf {vrf}
    * show consistency-checker service-acceleration vlan {vlan}

Service state and affinity are read from output, never inferred from topology.
"""

import re

from genie.metaparser import MetaParser
from genie.metaparser.util.schemaengine import Any, ListOf, Optional


class ShowServiceAccelerationStatusSchema(MetaParser):
    """Schema for:

    * show service-acceleration status
    * show service-acceleration status detail
    * show service-acceleration status details
    """

    schema = {
        "service_system": {
            Any(): {
                Optional("source_interface"): str,
                Optional("source_ip"): str,
                Optional("load_balance_mode"): str,
                Optional("agent_status"): str,
                Optional("agent_health_status"): str,
                Optional("controller_connection_status"): str,
                Optional("agent_ha_status"): str,
                Optional("services"): {
                    Any(): {
                        "service_status": str,
                        Optional("vrfs"): {
                            Any(): {"operational_state": str, "affinity": str}
                        },
                        Optional("vlans"): {
                            Any(): {"operational_state": str, "affinity": str}
                        },
                    }
                },
            }
        }
    }


class ShowServiceAccelerationStatus(ShowServiceAccelerationStatusSchema):
    """Parse:

    * show service-acceleration status
    * show service-acceleration status detail
    * show service-acceleration status details
    """

    cli_command = [
        "show service-acceleration status",
        "show service-acceleration status {detail}",
    ]

    def cli(self, detail=None, output=None):
        if detail not in (None, "detail", "details"):
            raise ValueError("detail must be 'detail' or 'details'")
        if output is None:
            command = self.cli_command[0]
            if detail is not None:
                command += " " + detail
            output = self.device.execute(command)
        result = {}
        system = None
        service = None
        table = None
        # Service System: hypershield
        p_system = re.compile(r"^Service +System: +(?P<name>\S+)$")
        # Source Interface: loopback100 (192.0.2.1)
        p_source = re.compile(
            r"^Source +Interface: +(?P<interface>\S+)(?: +\((?P<address>[^)]+)\))?$"
        )
        # Agent Status: firewall-ready,redirect-installed
        p_field = re.compile(
            r"^(?P<key>DPU Load-balance Mode|Agent Status|Agent Health Status|Controller Connection Status|Agent HA Status): +(?P<value>.+)$"
        )
        # Firewall: in-service
        p_service = re.compile(
            r"^(?P<service>Firewall): +(?P<state>\S+)$", re.I
        )
        # VRF                              Operational State
        # Affinity(DPU)
        p_table = re.compile(
            r"^(?P<table>VRF|VLAN) +Operational +State +Affinity\(DPU\)$"
        )
        # tenant-a                         forwarding ready        1-2
        p_row = re.compile(
            r"^(?P<name>\S+) +(?P<state>.+?) +(?P<affinity>\d+(?:-\d+)?|dynamic|isolate|--)\s*$"
        )
        fields = {
            "DPU Load-balance Mode": "load_balance_mode",
            "Agent Status": "agent_status",
            "Agent Health Status": "agent_health_status",
            "Controller Connection Status": "controller_connection_status",
            "Agent HA Status": "agent_ha_status",
        }
        for line in output.splitlines():
            line = line.strip()
            # Service System: hypershield
            match = p_system.match(line)
            if match:
                system = result.setdefault("service_system", {}).setdefault(
                    match["name"], {}
                )
                service = table = None
                continue
            if system is None:
                continue
            # Source Interface: loopback100 (192.0.2.1)
            match = p_source.match(line)
            if match:
                system["source_interface"] = match["interface"]
                if match["address"]:
                    system["source_ip"] = match["address"]
                continue
            # Agent Status: firewall-ready,redirect-installed
            match = p_field.match(line)
            if match:
                system[fields[match["key"]]] = match["value"].strip()
                continue
            # Firewall: in-service
            match = p_service.match(line)
            if match:
                service = system.setdefault("services", {}).setdefault(
                    match["service"].lower(), {}
                )
                service["service_status"] = match["state"]
                table = None
                continue
            # VRF                              Operational State
            # Affinity(DPU)
            match = p_table.match(line)
            if match:
                table = "vrfs" if match["table"] == "VRF" else "vlans"
                continue
            # tenant-a                         forwarding ready        1-2
            match = p_row.match(line)
            if match and service is not None and table:
                service.setdefault(table, {})[match["name"]] = {
                    "operational_state": match["state"].strip(),
                    "affinity": match["affinity"],
                }
        return result


class ShowServiceAccelerationHaStatusSchema(MetaParser):
    """Schema for:

    * show service-acceleration high-availability status
    """

    schema = {
        "service_system": str,
        Optional("ha_source_interface"): str,
        Optional("ha_source_ip"): str,
        Optional("ha_admin_state"): str,
        Optional("agent_service"): str,
        Optional("agent_status"): str,
        Optional("agent_ha_status"): str,
        Optional("peers"): ListOf(
            {
                "peer_ip": str,
                "peer_service_state": str,
                "ha_state": str,
                Optional("reason"): str,
            }
        ),
    }


class ShowServiceAccelerationHaStatus(ShowServiceAccelerationHaStatusSchema):
    """show service-acceleration high-availability status."""

    cli_command = "show service-acceleration high-availability status"

    def cli(self, output=None):
        if output is None:
            output = self.device.execute(self.cli_command)
        result = {}
        # Service System: hypershield
        p_system = re.compile(r"^Service +System: +(?P<name>\S+)$")
        # HA Source Interface: loopback1000 (192.0.2.1)
        p_source = re.compile(
            r"^HA +Source +Interface: +(?P<interface>\S+)(?: +\((?P<address>[^)]+)\))?$"
        )
        # Agent Status for Service Firewall: ready
        p_agent = re.compile(
            r"^Agent +Status +for +Service +(?P<service>\S+): +(?P<state>.+)$"
        )
        # HA Admin State: no-shutdown
        p_state = re.compile(
            r"^(?P<key>HA Admin State|Agent HA Status): +(?P<state>.+)$"
        )
        # 192.0.2.2       unknown             no-ha               no peer
        # connectivity
        p_peer = re.compile(
            r"^(?P<address>[\da-fA-F:.]+) +(?P<service>\S+) +(?P<state>\S+)(?: +(?P<reason>.+))?$"
        )
        for line in output.splitlines():
            line = line.strip()
            # Service System: hypershield
            match = p_system.match(line)
            if match:
                result["service_system"] = match["name"]
                continue
            # HA Source Interface: loopback1000 (192.0.2.1)
            match = p_source.match(line)
            if match:
                result["ha_source_interface"] = match["interface"]
                if match["address"]:
                    result["ha_source_ip"] = match["address"]
                continue
            # Agent Status for Service Firewall: ready
            match = p_agent.match(line)
            if match:
                result["agent_service"] = match["service"]
                result["agent_status"] = match["state"]
                continue
            # HA Admin State: no-shutdown
            match = p_state.match(line)
            if match:
                key = (
                    "ha_admin_state"
                    if match["key"] == "HA Admin State"
                    else "agent_ha_status"
                )
                result[key] = match["state"]
                continue
            # 192.0.2.2       unknown             no-ha               no peer
            # connectivity
            match = p_peer.match(line)
            if match:
                peer = {
                    "peer_ip": match["address"],
                    "peer_service_state": match["service"],
                    "ha_state": match["state"],
                }
                if match["reason"]:
                    peer["reason"] = match["reason"].strip()
                result.setdefault("peers", []).append(peer)
        return result


class ShowServiceAccelerationAgentStatusSchema(MetaParser):
    """Schema for:

    * show system internal service-acceleration agent status
    """

    schema = {"applications": {Any(): {"state": str}}}


class ShowServiceAccelerationAgentStatus(
    ShowServiceAccelerationAgentStatusSchema
):
    """show system internal service-acceleration agent status."""

    cli_command = "show system internal service-acceleration agent status"

    def cli(self, output=None):
        if output is None:
            output = self.device.execute(self.cli_command)
        result = {}
        # HypershieldAgent                         started
        p_row = re.compile(
            r"^(?P<application>\S+) +(?P<state>started|stopped|starting|stopping|failed|running)\s*$",
            re.I,
        )
        for line in output.splitlines():
            # HypershieldAgent                         started
            match = p_row.match(line.strip())
            if match:
                result.setdefault("applications", {})[match["application"]] = {
                    "state": match["state"].lower()
                }
        return result


class ShowSasConsistencyCheckerSchema(MetaParser):
    """Schema for:

    * show consistency-checker service-acceleration vrf {vrf}
    * show consistency-checker service-acceleration vlan {vlan}
    """

    schema = {
        "checks": ListOf(
            {
                "status": str,
                "message": str,
                Optional("section"): str,
                Optional("scope"): str,
            }
        )
    }


class ShowSasConsistencyChecker(ShowSasConsistencyCheckerSchema):
    """Parse:

    * show consistency-checker service-acceleration vrf {vrf}
    * show consistency-checker service-acceleration vlan {vlan}
    """

    cli_command = [
        "show consistency-checker service-acceleration vrf {vrf}",
        "show consistency-checker service-acceleration vlan {vlan}",
    ]

    def cli(self, vrf=None, vlan=None, output=None):
        if output is None:
            if (vrf is None) == (vlan is None):
                raise ValueError("Specify exactly one of vrf or vlan")
            if vrf is not None:
                command = self.cli_command[0].format(vrf=vrf)
            else:
                command = self.cli_command[1].format(vlan=vlan)
            output = self.device.execute(command)
        result = {}
        section = None
        scope = None
        # SAS MODULE AFFINITY CONSISTENCY
        p_section = re.compile(r"^(?P<section>[A-Z][A-Z -]{5,})$")
        # VLAN '11' is configured in Service-acceleration
        p_scope = re.compile(
            r"^(?:VRF|VLAN) +'(?P<scope>[^']+)' +is +configured"
        )
        # SUCCESS: Firewall admin state is in-service.
        p_check = re.compile(
            r"^(?P<status>SUCCESS|FAILURE|FAILED|FAIL|ERROR|WARNING): *(?P<message>.+)$",
            re.I,
        )
        for line in output.splitlines():
            line = line.strip()
            # SAS MODULE AFFINITY CONSISTENCY
            match = p_section.match(line)
            if match:
                section = match["section"]
                continue
            # VLAN '11' is configured in Service-acceleration
            match = p_scope.match(line)
            if match:
                scope = match["scope"]
                continue
            # SUCCESS: Firewall admin state is in-service.
            match = p_check.match(line)
            if match:
                entry = {
                    "status": match["status"].upper(),
                    "message": match["message"],
                }
                if section is not None:
                    entry["section"] = section
                if scope is not None:
                    entry["scope"] = scope
                result.setdefault("checks", []).append(entry)
        return result
