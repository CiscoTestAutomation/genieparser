"""NX-OS Docker inventory parsers.

Supported commands:
    * run bash sudo docker ps
    * run bash sudo docker images
"""

import re

from genie.metaparser import MetaParser
from genie.metaparser.util.schemaengine import Any, Optional

class RunBashDockerPsSchema(MetaParser):
    """Schema for:

    * run bash sudo docker ps
    """

    schema = {
        "containers": {
            Any(): {
                "container_id": str,
                "image": str,
                "status": str,
                "command": str,
                "created": str,
            }
        }
    }

class RunBashDockerPs(RunBashDockerPsSchema):
    """run bash sudo docker ps."""

    cli_command = "run bash sudo docker ps"

    def cli(self, output=None):
        if output is None:
            output = self.device.execute(self.cli_command)
        result = {}
        # 0a5999f18e27   isovalent/agw:10.0.0   "command" ... HypershieldAgent
        p_id = re.compile(r"^[a-f0-9]{12,64}$")
        # CONTAINER ID   IMAGE                  COMMAND
        p_header = re.compile(r"^CONTAINER ID +IMAGE +COMMAND")
        columns = None
        for line in output.splitlines():
            line = line.strip()
            # CONTAINER ID   IMAGE                  COMMAND
            if p_header.match(line):
                columns = re.split(r"\s{2,}", line)
                result.setdefault("containers", {})
                continue
            parts = re.split(r"\s{2,}", line)
            # 0a5999f18e27   isovalent/agw:10.0.0   "command" ...
            # HypershieldAgent
            if len(parts) >= 6 and columns and p_id.match(parts[0]):
                result.setdefault("containers", {})[parts[-1]] = {
                    "container_id": parts[0],
                    "image": parts[1],
                    "command": parts[2],
                    "created": parts[3],
                    "status": parts[4],
                }
        return result

class RunBashDockerImagesSchema(MetaParser):
    """Schema for:

    * run bash sudo docker images
    """

    schema = {
        "images": {
            Any(): {
                "image_id": str,
                "size": str,
                Optional("repository"): str,
                Optional("tag"): str,
                Optional("created"): str,
                Optional("content_size"): str,
                Optional("extra"): str,
            }
        }
    }

class RunBashDockerImages(RunBashDockerImagesSchema):
    """run bash sudo docker images, with legacy or current Docker columns."""

    cli_command = "run bash sudo docker images"

    def cli(self, output=None):
        if output is None:
            output = self.device.execute(self.cli_command)
        result = {}
        mode = None
        # Docker color escapes precede headers/values in the current format.
        p_ansi = re.compile(r"\x1b\[[0-?]*[ -/]*[@-~]")
        # REPOSITORY TAG IMAGE ID CREATED SIZE
        p_legacy = re.compile(r"^REPOSITORY +TAG +IMAGE ID +CREATED +SIZE$")
        # IMAGE                  ID             DISK USAGE   CONTENT SIZE
        # EXTRA
        p_current = re.compile(r"^IMAGE +ID +DISK USAGE +CONTENT SIZE")
        for line in output.splitlines():
            # Docker color escapes precede headers/values in the current
            # format.
            line = p_ansi.sub("", line).strip()
            # REPOSITORY TAG IMAGE ID CREATED SIZE
            if p_legacy.match(line):
                mode = "legacy"
                result.setdefault("images", {})
                continue
            # IMAGE                  ID             DISK USAGE   CONTENT SIZE
            # EXTRA
            if p_current.match(line):
                mode = "current"
                result.setdefault("images", {})
                continue
            parts = re.split(r"\s{2,}", line)
            if mode == "legacy" and len(parts) == 5:
                name = parts[0] + ":" + parts[1]
                result["images"][name] = {
                    "repository": parts[0],
                    "tag": parts[1],
                    "image_id": parts[2],
                    "created": parts[3],
                    "size": parts[4],
                }
            elif mode == "current" and len(parts) >= 4:
                entry = {
                    "image_id": parts[1],
                    "size": parts[2],
                    "content_size": parts[3],
                }
                if len(parts) > 4:
                    entry["extra"] = parts[4]
                result["images"][parts[0]] = entry
        return result
