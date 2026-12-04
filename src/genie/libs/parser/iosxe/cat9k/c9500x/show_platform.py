import re

from genie.libs.parser.iosxe.cat9k.c9550.show_platform import(
    ShowEnvironmentAllSchema as ShowEnvironmentAllSchema_C9500X,
    ShowEnvironmentAll as ShowEnvironmentAll_C9500X
)

class ShowEnvironmentAllSchema(ShowEnvironmentAllSchema_C9500X):
    """Schema for show environment all on C9500X"""

class ShowEnvironmentAll(ShowEnvironmentAll_C9500X):
    """Parser for show environment all on C9500X"""