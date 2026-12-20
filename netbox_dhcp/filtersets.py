# SPDX-License-Identifier: AGPL-3.0-or-later
from __future__ import annotations

from typing import TYPE_CHECKING, ClassVar

import django_filters
from dcim.models import Device
from django.db.models import Q
from netbox.filtersets import NetBoxModelFilterSet

if TYPE_CHECKING:
    from django.db.models import QuerySet

from .choices import DHCPBackendChoices, DHCPv6PeerRoleChoices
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


class DHCPScopeFilterSet(NetBoxModelFilterSet):
    device_id: django_filters.ModelMultipleChoiceFilter = django_filters.ModelMultipleChoiceFilter(
        field_name="device", queryset=Device.objects.all(), label="Device (ID)"
    )
    backend: django_filters.MultipleChoiceFilter = django_filters.MultipleChoiceFilter(choices=DHCPBackendChoices)

    class Meta:
        model = DHCPScope
        fields: ClassVar[tuple[str, ...]] = ("id", "name", "interface_name", "enabled", "domain_name")

    def search(self, queryset: QuerySet[DHCPScope], name: str, value: str) -> QuerySet[DHCPScope]:
        return queryset.filter(
            Q(name__icontains=value)
            | Q(interface_name__icontains=value)
            | Q(description__icontains=value)
            | Q(domain_name__icontains=value)
        )


class DHCPReservationFilterSet(NetBoxModelFilterSet):
    scope_id: django_filters.ModelMultipleChoiceFilter = django_filters.ModelMultipleChoiceFilter(
        field_name="scope", queryset=DHCPScope.objects.all(), label="Scope (ID)"
    )

    class Meta:
        model = DHCPReservation
        fields: ClassVar[tuple[str, ...]] = ("id", "mac_address", "ip_address", "hostname")

    def search(self, queryset: QuerySet[DHCPReservation], name: str, value: str) -> QuerySet[DHCPReservation]:
        return queryset.filter(
            Q(mac_address__icontains=value) | Q(ip_address__icontains=value) | Q(hostname__icontains=value)
        )


class DHCPOptionFilterSet(NetBoxModelFilterSet):
    scope_id: django_filters.ModelMultipleChoiceFilter = django_filters.ModelMultipleChoiceFilter(
        field_name="scope", queryset=DHCPScope.objects.all(), label="Scope (ID)"
    )

    class Meta:
        model = DHCPOption
        fields: ClassVar[tuple[str, ...]] = ("id", "number", "value")

    def search(self, queryset: QuerySet[DHCPOption], name: str, value: str) -> QuerySet[DHCPOption]:
        return queryset.filter(Q(value__icontains=value))


class DHCPBootEntryFilterSet(NetBoxModelFilterSet):
    scope_id: django_filters.ModelMultipleChoiceFilter = django_filters.ModelMultipleChoiceFilter(
        field_name="scope", queryset=DHCPScope.objects.all(), label="Scope (ID)"
    )

    class Meta:
        model = DHCPBootEntry
        fields: ClassVar[tuple[str, ...]] = ("id", "client_arch", "boot_file", "tftp_server")

    def search(self, queryset: QuerySet[DHCPBootEntry], name: str, value: str) -> QuerySet[DHCPBootEntry]:
        return queryset.filter(Q(boot_file__icontains=value) | Q(tftp_server__icontains=value))


class DHCPv6SubnetFilterSet(NetBoxModelFilterSet):
    device_id: django_filters.ModelMultipleChoiceFilter = django_filters.ModelMultipleChoiceFilter(
        field_name="device", queryset=Device.objects.all(), label="Device (ID)"
    )

    class Meta:
        model = DHCPv6Subnet
        fields: ClassVar[tuple[str, ...]] = ("id", "name", "interface_name", "enabled")

    def search(self, queryset: QuerySet[DHCPv6Subnet], name: str, value: str) -> QuerySet[DHCPv6Subnet]:
        return queryset.filter(
            Q(name__icontains=value) | Q(interface_name__icontains=value) | Q(domain_search__icontains=value)
        )


class DHCPv6ReservationFilterSet(NetBoxModelFilterSet):
    subnet_id: django_filters.ModelMultipleChoiceFilter = django_filters.ModelMultipleChoiceFilter(
        field_name="subnet", queryset=DHCPv6Subnet.objects.all(), label="Subnet (ID)"
    )

    class Meta:
        model = DHCPv6Reservation
        fields: ClassVar[tuple[str, ...]] = ("id", "duid", "ip_address", "hostname")

    def search(self, queryset: QuerySet[DHCPv6Reservation], name: str, value: str) -> QuerySet[DHCPv6Reservation]:
        return queryset.filter(Q(duid__icontains=value) | Q(ip_address__icontains=value) | Q(hostname__icontains=value))


class DHCPv6PDPoolFilterSet(NetBoxModelFilterSet):
    subnet_id: django_filters.ModelMultipleChoiceFilter = django_filters.ModelMultipleChoiceFilter(
        field_name="subnet", queryset=DHCPv6Subnet.objects.all(), label="Subnet (ID)"
    )

    class Meta:
        model = DHCPv6PDPool
        fields: ClassVar[tuple[str, ...]] = ("id", "prefix", "prefix_len", "delegated_len")

    def search(self, queryset: QuerySet[DHCPv6PDPool], name: str, value: str) -> QuerySet[DHCPv6PDPool]:
        return queryset.filter(Q(prefix__icontains=value) | Q(description__icontains=value))


class DHCPv6PeerFilterSet(NetBoxModelFilterSet):
    device_id: django_filters.ModelMultipleChoiceFilter = django_filters.ModelMultipleChoiceFilter(
        field_name="device", queryset=Device.objects.all(), label="Device (ID)"
    )
    role: django_filters.MultipleChoiceFilter = django_filters.MultipleChoiceFilter(choices=DHCPv6PeerRoleChoices)

    class Meta:
        model = DHCPv6Peer
        fields: ClassVar[tuple[str, ...]] = ("id", "name", "url")

    def search(self, queryset: QuerySet[DHCPv6Peer], name: str, value: str) -> QuerySet[DHCPv6Peer]:
        return queryset.filter(Q(name__icontains=value) | Q(url__icontains=value))
