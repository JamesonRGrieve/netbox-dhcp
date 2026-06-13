# SPDX-License-Identifier: AGPL-3.0-or-later
"""Choice sets for the DHCP model."""
from utilities.choices import ChoiceSet


class DHCPBackendChoices(ChoiceSet):
    """The DHCP server implementation that serves a scope."""

    ISC = "isc"
    KEA = "kea"
    DNSMASQ = "dnsmasq"
    OTHER = "other"
    CHOICES = [
        (ISC, "ISC dhcpd"),
        (KEA, "Kea"),
        (DNSMASQ, "dnsmasq"),
        (OTHER, "Other"),
    ]
