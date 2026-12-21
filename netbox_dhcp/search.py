# SPDX-License-Identifier: AGPL-3.0-or-later
"""Global search: NetBox's search box finds these records by name first, then by their other text."""

from __future__ import annotations

from netbox.search import SearchIndex

from .models import DHCPBootEntry, DHCPReservation, DHCPScope, DHCPv6PDPool, DHCPv6Peer, DHCPv6Reservation, DHCPv6Subnet


class DHCPBootEntryIndex(SearchIndex):
    model = DHCPBootEntry
    fields: tuple[tuple[str, int], ...] = (("boot_file", 100), ("description", 500))
    display_attrs: tuple[str, ...] = ("description",)


class DHCPReservationIndex(SearchIndex):
    model = DHCPReservation
    fields: tuple[tuple[str, int], ...] = (
        ("hostname", 100),
        ("mac_address", 150),
        ("ip_address", 150),
        ("description", 500),
    )
    display_attrs: tuple[str, ...] = ("description",)


class DHCPScopeIndex(SearchIndex):
    model = DHCPScope
    fields: tuple[tuple[str, int], ...] = (
        ("name", 100),
        ("interface_name", 300),
        ("domain_name", 300),
        ("description", 500),
    )
    display_attrs: tuple[str, ...] = ("description",)


class DHCPv6PDPoolIndex(SearchIndex):
    model = DHCPv6PDPool
    fields: tuple[tuple[str, int], ...] = (("prefix", 100), ("description", 500))
    display_attrs: tuple[str, ...] = ("description",)


class DHCPv6PeerIndex(SearchIndex):
    model = DHCPv6Peer
    fields: tuple[tuple[str, int], ...] = (("name", 100), ("url", 300))
    display_attrs: tuple[str, ...] = ()


class DHCPv6ReservationIndex(SearchIndex):
    model = DHCPv6Reservation
    fields: tuple[tuple[str, int], ...] = (("hostname", 100), ("duid", 150), ("ip_address", 150), ("description", 500))
    display_attrs: tuple[str, ...] = ("description",)


class DHCPv6SubnetIndex(SearchIndex):
    model = DHCPv6Subnet
    fields: tuple[tuple[str, int], ...] = (("name", 100), ("interface_name", 300))
    display_attrs: tuple[str, ...] = ()


indexes: tuple[type[SearchIndex], ...] = (
    DHCPBootEntryIndex,
    DHCPReservationIndex,
    DHCPScopeIndex,
    DHCPv6PDPoolIndex,
    DHCPv6PeerIndex,
    DHCPv6ReservationIndex,
    DHCPv6SubnetIndex,
)
