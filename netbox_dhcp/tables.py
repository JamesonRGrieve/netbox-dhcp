# SPDX-License-Identifier: AGPL-3.0-or-later
from __future__ import annotations

from collections.abc import Sequence
from typing import Any

import django_tables2 as tables
from netbox.tables import NetBoxTable, columns

from .models import (
    DHCPBootEntry,
    DHCPOption,
    DHCPReservation,
    DHCPScope,
    DHCPv6PDPool,
    DHCPv6Peer,
    DHCPv6Reservation,
    DHCPv6Subnet,
)


class DHCPScopeTable(NetBoxTable):
    device: tables.Column = tables.Column(linkify=True)
    name: Any = tables.Column(linkify=True)
    prefix: Any = tables.Column(linkify=True)
    backend: columns.ChoiceFieldColumn = columns.ChoiceFieldColumn()
    tags: columns.TagColumn = columns.TagColumn(url_name="plugins:netbox_dhcp:dhcpscope_list")

    class Meta(NetBoxTable.Meta):
        model = DHCPScope
        fields: Sequence[str] = (
            "pk",
            "id",
            "device",
            "name",
            "interface_name",
            "prefix",
            "range_start",
            "range_end",
            "gateway",
            "dns_servers",
            "domain_name",
            "default_lease_time",
            "max_lease_time",
            "backend",
            "enabled",
            "description",
            "tags",
            "created",
            "last_updated",
        )
        default_columns: Sequence[str] = ("device", "name", "interface_name", "range_start", "range_end", "enabled")


class DHCPReservationTable(NetBoxTable):
    scope: tables.Column = tables.Column(linkify=True)
    ip_address: tables.Column = tables.Column(linkify=False)
    tags: columns.TagColumn = columns.TagColumn(url_name="plugins:netbox_dhcp:dhcpreservation_list")

    class Meta(NetBoxTable.Meta):
        model = DHCPReservation
        fields: Sequence[str] = (
            "pk",
            "id",
            "scope",
            "mac_address",
            "ip_address",
            "hostname",
            "description",
            "tags",
            "created",
            "last_updated",
        )
        default_columns: Sequence[str] = ("id", "scope", "mac_address", "ip_address", "hostname")


class DHCPOptionTable(NetBoxTable):
    scope: tables.Column = tables.Column(linkify=True)
    tags: columns.TagColumn = columns.TagColumn(url_name="plugins:netbox_dhcp:dhcpoption_list")

    class Meta(NetBoxTable.Meta):
        model = DHCPOption
        fields: Sequence[str] = ("pk", "id", "scope", "number", "value", "tags", "created", "last_updated")
        default_columns: Sequence[str] = ("id", "scope", "number", "value")


class DHCPBootEntryTable(NetBoxTable):
    scope: tables.Column = tables.Column(linkify=True)
    tags: columns.TagColumn = columns.TagColumn(url_name="plugins:netbox_dhcp:dhcpbootentry_list")

    class Meta(NetBoxTable.Meta):
        model = DHCPBootEntry
        fields: Sequence[str] = (
            "pk",
            "id",
            "scope",
            "client_arch",
            "boot_file",
            "tftp_server",
            "description",
            "tags",
            "created",
            "last_updated",
        )
        default_columns: Sequence[str] = ("id", "scope", "client_arch", "boot_file", "tftp_server")


class DHCPv6SubnetTable(NetBoxTable):
    device: tables.Column = tables.Column(linkify=True)
    name: Any = tables.Column(linkify=True)
    prefix: Any = tables.Column(linkify=True)
    tags: columns.TagColumn = columns.TagColumn(url_name="plugins:netbox_dhcp:dhcpv6subnet_list")

    class Meta(NetBoxTable.Meta):
        model = DHCPv6Subnet
        fields: Sequence[str] = (
            "pk",
            "id",
            "device",
            "name",
            "prefix",
            "interface_name",
            "pools",
            "dns_servers",
            "domain_search",
            "enabled",
            "tags",
            "created",
            "last_updated",
        )
        default_columns: Sequence[str] = ("device", "name", "prefix", "interface_name", "enabled")


class DHCPv6ReservationTable(NetBoxTable):
    subnet: tables.Column = tables.Column(linkify=True)
    ip_address: tables.Column = tables.Column(linkify=False)
    tags: columns.TagColumn = columns.TagColumn(url_name="plugins:netbox_dhcp:dhcpv6reservation_list")

    class Meta(NetBoxTable.Meta):
        model = DHCPv6Reservation
        fields: Sequence[str] = (
            "pk",
            "id",
            "subnet",
            "duid",
            "ip_address",
            "hostname",
            "description",
            "tags",
            "created",
            "last_updated",
        )
        default_columns: Sequence[str] = ("id", "subnet", "duid", "ip_address", "hostname")


class DHCPv6PDPoolTable(NetBoxTable):
    subnet: tables.Column = tables.Column(linkify=True)
    tags: columns.TagColumn = columns.TagColumn(url_name="plugins:netbox_dhcp:dhcpv6pdpool_list")

    class Meta(NetBoxTable.Meta):
        model = DHCPv6PDPool
        fields: Sequence[str] = (
            "pk",
            "id",
            "subnet",
            "prefix",
            "prefix_len",
            "delegated_len",
            "description",
            "tags",
            "created",
            "last_updated",
        )
        default_columns: Sequence[str] = ("id", "subnet", "prefix", "prefix_len", "delegated_len")


class DHCPv6PeerTable(NetBoxTable):
    device: tables.Column = tables.Column(linkify=True)
    name: Any = tables.Column(linkify=True)
    role: columns.ChoiceFieldColumn = columns.ChoiceFieldColumn()
    tags: columns.TagColumn = columns.TagColumn(url_name="plugins:netbox_dhcp:dhcpv6peer_list")

    class Meta(NetBoxTable.Meta):
        model = DHCPv6Peer
        fields: Sequence[str] = ("pk", "id", "device", "name", "url", "role", "tags", "created", "last_updated")
        default_columns: Sequence[str] = ("device", "name", "url", "role")
