# SPDX-License-Identifier: AGPL-3.0-or-later
from __future__ import annotations

from typing import Any, ClassVar

from dcim.models import Device
from django import forms
from ipam.models import Prefix
from netbox.forms import NetBoxModelFilterSetForm, NetBoxModelForm
from utilities.forms.fields import (
    DynamicModelChoiceField,
    DynamicModelMultipleChoiceField,
    TagFilterField,
)
from utilities.forms.rendering import FieldSet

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


class DHCPScopeForm(NetBoxModelForm):
    device: DynamicModelChoiceField = DynamicModelChoiceField(queryset=Device.objects.all())
    prefix: Any = DynamicModelChoiceField(queryset=Prefix.objects.all(), required=False)

    fieldsets: tuple[FieldSet, ...] = (
        FieldSet("device", "name", "interface_name", "prefix", "enabled", name="Scope"),
        FieldSet("range_start", "range_end", "gateway", name="Pool"),
        FieldSet("dns_servers", "domain_name", "default_lease_time", "max_lease_time", "backend", name="Options"),
        FieldSet("description", "tags", name="Misc"),
    )

    class Meta:
        model = DHCPScope
        fields: tuple[str, ...] = (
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
        )


class DHCPReservationForm(NetBoxModelForm):
    scope: DynamicModelChoiceField = DynamicModelChoiceField(queryset=DHCPScope.objects.all())

    class Meta:
        model = DHCPReservation
        fields: ClassVar[tuple[str, ...]] = ("scope", "mac_address", "ip_address", "hostname", "description", "tags")


class DHCPOptionForm(NetBoxModelForm):
    scope: DynamicModelChoiceField = DynamicModelChoiceField(queryset=DHCPScope.objects.all())

    class Meta:
        model = DHCPOption
        fields: ClassVar[tuple[str, ...]] = ("scope", "number", "value", "tags")


class DHCPBootEntryForm(NetBoxModelForm):
    scope: DynamicModelChoiceField = DynamicModelChoiceField(queryset=DHCPScope.objects.all())

    class Meta:
        model = DHCPBootEntry
        fields: ClassVar[tuple[str, ...]] = ("scope", "client_arch", "boot_file", "tftp_server", "description", "tags")


class DHCPScopeFilterForm(NetBoxModelFilterSetForm):
    model = DHCPScope
    device_id: DynamicModelMultipleChoiceField = DynamicModelMultipleChoiceField(
        queryset=Device.objects.all(), required=False, label="Device"
    )
    backend: forms.MultipleChoiceField = forms.MultipleChoiceField(choices=DHCPBackendChoices, required=False)
    enabled: forms.NullBooleanField = forms.NullBooleanField(required=False)
    tag: TagFilterField = TagFilterField(DHCPScope)


class DHCPReservationFilterForm(NetBoxModelFilterSetForm):
    model = DHCPReservation
    scope_id: DynamicModelMultipleChoiceField = DynamicModelMultipleChoiceField(
        queryset=DHCPScope.objects.all(), required=False, label="Scope"
    )
    tag: TagFilterField = TagFilterField(DHCPReservation)


class DHCPOptionFilterForm(NetBoxModelFilterSetForm):
    model = DHCPOption
    scope_id: DynamicModelMultipleChoiceField = DynamicModelMultipleChoiceField(
        queryset=DHCPScope.objects.all(), required=False, label="Scope"
    )
    tag: TagFilterField = TagFilterField(DHCPOption)


class DHCPBootEntryFilterForm(NetBoxModelFilterSetForm):
    model = DHCPBootEntry
    scope_id: DynamicModelMultipleChoiceField = DynamicModelMultipleChoiceField(
        queryset=DHCPScope.objects.all(), required=False, label="Scope"
    )
    tag: TagFilterField = TagFilterField(DHCPBootEntry)


class DHCPv6SubnetForm(NetBoxModelForm):
    device: DynamicModelChoiceField = DynamicModelChoiceField(queryset=Device.objects.all())
    prefix: Any = DynamicModelChoiceField(queryset=Prefix.objects.all(), required=False)

    fieldsets: tuple[FieldSet, ...] = (
        FieldSet("device", "name", "prefix", "interface_name", "enabled", name="Subnet"),
        FieldSet("pools", name="Pools"),
        FieldSet("dns_servers", "domain_search", name="Options"),
        FieldSet("tags", name="Misc"),
    )

    class Meta:
        model = DHCPv6Subnet
        fields: ClassVar[tuple[str, ...]] = (
            "device",
            "name",
            "prefix",
            "interface_name",
            "pools",
            "dns_servers",
            "domain_search",
            "enabled",
            "tags",
        )


class DHCPv6ReservationForm(NetBoxModelForm):
    subnet: DynamicModelChoiceField = DynamicModelChoiceField(queryset=DHCPv6Subnet.objects.all())

    class Meta:
        model = DHCPv6Reservation
        fields: ClassVar[tuple[str, ...]] = ("subnet", "duid", "ip_address", "hostname", "description", "tags")


class DHCPv6PDPoolForm(NetBoxModelForm):
    subnet: DynamicModelChoiceField = DynamicModelChoiceField(queryset=DHCPv6Subnet.objects.all())

    class Meta:
        model = DHCPv6PDPool
        fields: ClassVar[tuple[str, ...]] = ("subnet", "prefix", "prefix_len", "delegated_len", "description", "tags")


class DHCPv6PeerForm(NetBoxModelForm):
    device: DynamicModelChoiceField = DynamicModelChoiceField(queryset=Device.objects.all())

    class Meta:
        model = DHCPv6Peer
        fields: ClassVar[tuple[str, ...]] = ("device", "name", "url", "role", "tags")


class DHCPv6SubnetFilterForm(NetBoxModelFilterSetForm):
    model = DHCPv6Subnet
    device_id: DynamicModelMultipleChoiceField = DynamicModelMultipleChoiceField(
        queryset=Device.objects.all(), required=False, label="Device"
    )
    enabled: forms.NullBooleanField = forms.NullBooleanField(required=False)
    tag: TagFilterField = TagFilterField(DHCPv6Subnet)


class DHCPv6ReservationFilterForm(NetBoxModelFilterSetForm):
    model = DHCPv6Reservation
    subnet_id: DynamicModelMultipleChoiceField = DynamicModelMultipleChoiceField(
        queryset=DHCPv6Subnet.objects.all(), required=False, label="Subnet"
    )
    tag: TagFilterField = TagFilterField(DHCPv6Reservation)


class DHCPv6PDPoolFilterForm(NetBoxModelFilterSetForm):
    model = DHCPv6PDPool
    subnet_id: DynamicModelMultipleChoiceField = DynamicModelMultipleChoiceField(
        queryset=DHCPv6Subnet.objects.all(), required=False, label="Subnet"
    )
    tag: TagFilterField = TagFilterField(DHCPv6PDPool)


class DHCPv6PeerFilterForm(NetBoxModelFilterSetForm):
    model = DHCPv6Peer
    device_id: DynamicModelMultipleChoiceField = DynamicModelMultipleChoiceField(
        queryset=Device.objects.all(), required=False, label="Device"
    )
    role: forms.MultipleChoiceField = forms.MultipleChoiceField(choices=DHCPv6PeerRoleChoices, required=False)
    tag: TagFilterField = TagFilterField(DHCPv6Peer)
