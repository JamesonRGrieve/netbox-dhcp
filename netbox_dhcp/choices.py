# SPDX-License-Identifier: AGPL-3.0-or-later
"""Choice sets for the DHCP model."""

from collections.abc import Sequence
from typing import Any, ClassVar

from utilities.choices import ChoiceSet


class DHCPBackendChoices(ChoiceSet):
    """The DHCP server implementation that serves a scope."""

    ISC = "isc"
    KEA = "kea"
    DNSMASQ = "dnsmasq"
    OTHER = "other"
    CHOICES: ClassVar[Sequence[tuple[Any, ...]]] = (
        (ISC, "ISC dhcpd"),
        (KEA, "Kea"),
        (DNSMASQ, "dnsmasq"),
        (OTHER, "Other"),
    )


class DHCPv6PeerRoleChoices(ChoiceSet):
    """The HA role a DHCPv6 control-plane peer plays for a device."""

    PRIMARY = "primary"
    SECONDARY = "secondary"
    STANDBY = "standby"
    BACKUP = "backup"
    CHOICES: ClassVar[Sequence[tuple[Any, ...]]] = (
        (PRIMARY, "Primary"),
        (SECONDARY, "Secondary"),
        (STANDBY, "Standby"),
        (BACKUP, "Backup"),
    )
