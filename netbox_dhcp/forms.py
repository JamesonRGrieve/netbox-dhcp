# SPDX-License-Identifier: AGPL-3.0-or-later
from typing import Any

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
    device = DynamicModelChoiceField(queryset=Device.objects.all())
    prefix: Any = DynamicModelChoiceField(queryset=Prefix.objects.all(), required=False)

    fieldsets = (
        FieldSet("device", "name", "interface_name", "prefix", "enabled", name="Scope"),
        FieldSet("range_start", "range_end", "gateway", name="Pool"),
        FieldSet("dns_servers", "domain_name", "default_lease_time", "max_lease_time", "backend", name="Options"),
        FieldSet("description", "tags", name="Misc"),
    )

    class Meta:
        model = DHCPScope
        fields = (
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
    scope = DynamicModelChoiceField(queryset=DHCPScope.objects.all())

    class Meta:
        model = DHCPReservation
        fields = ("scope", "mac_address", "ip_address", "hostname", "description", "tags")


class DHCPOptionForm(NetBoxModelForm):
    scope = DynamicModelChoiceField(queryset=DHCPScope.objects.all())

    class Meta:
        model = DHCPOption
        fields = ("scope", "number", "value", "tags")


class DHCPBootEntryForm(NetBoxModelForm):
    scope = DynamicModelChoiceField(queryset=DHCPScope.objects.all())

    class Meta:
        model = DHCPBootEntry
        fields = ("scope", "client_arch", "boot_file", "tftp_server", "description", "tags")


class DHCPScopeFilterForm(NetBoxModelFilterSetForm):
    model = DHCPScope
    device_id = DynamicModelMultipleChoiceField(queryset=Device.objects.all(), required=False, label="Device")
    backend = forms.MultipleChoiceField(choices=DHCPBackendChoices, required=False)
    enabled = forms.NullBooleanField(required=False)
    tag = TagFilterField(DHCPScope)


class DHCPReservationFilterForm(NetBoxModelFilterSetForm):
    model = DHCPReservation
    scope_id = DynamicModelMultipleChoiceField(queryset=DHCPScope.objects.all(), required=False, label="Scope")
    tag = TagFilterField(DHCPReservation)


class DHCPOptionFilterForm(NetBoxModelFilterSetForm):
    model = DHCPOption
    scope_id = DynamicModelMultipleChoiceField(queryset=DHCPScope.objects.all(), required=False, label="Scope")
    tag = TagFilterField(DHCPOption)


class DHCPBootEntryFilterForm(NetBoxModelFilterSetForm):
    model = DHCPBootEntry
    scope_id = DynamicModelMultipleChoiceField(queryset=DHCPScope.objects.all(), required=False, label="Scope")
    tag = TagFilterField(DHCPBootEntry)


class DHCPv6SubnetForm(NetBoxModelForm):
    device = DynamicModelChoiceField(queryset=Device.objects.all())
    prefix: Any = DynamicModelChoiceField(queryset=Prefix.objects.all(), required=False)

    fieldsets = (
        FieldSet("device", "name", "prefix", "interface_name", "enabled", name="Subnet"),
        FieldSet("pools", name="Pools"),
        FieldSet("dns_servers", "domain_search", name="Options"),
        FieldSet("tags", name="Misc"),
    )

    class Meta:
        model = DHCPv6Subnet
        fields = (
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
    subnet = DynamicModelChoiceField(queryset=DHCPv6Subnet.objects.all())

    class Meta:
        model = DHCPv6Reservation
        fields = ("subnet", "duid", "ip_address", "hostname", "description", "tags")


class DHCPv6PDPoolForm(NetBoxModelForm):
    subnet = DynamicModelChoiceField(queryset=DHCPv6Subnet.objects.all())

    class Meta:
        model = DHCPv6PDPool
        fields = ("subnet", "prefix", "prefix_len", "delegated_len", "description", "tags")


class DHCPv6PeerForm(NetBoxModelForm):
    device = DynamicModelChoiceField(queryset=Device.objects.all())

    class Meta:
        model = DHCPv6Peer
        fields = ("device", "name", "url", "role", "tags")


class DHCPv6SubnetFilterForm(NetBoxModelFilterSetForm):
    model = DHCPv6Subnet
    device_id = DynamicModelMultipleChoiceField(queryset=Device.objects.all(), required=False, label="Device")
    enabled = forms.NullBooleanField(required=False)
    tag = TagFilterField(DHCPv6Subnet)


class DHCPv6ReservationFilterForm(NetBoxModelFilterSetForm):
    model = DHCPv6Reservation
    subnet_id = DynamicModelMultipleChoiceField(queryset=DHCPv6Subnet.objects.all(), required=False, label="Subnet")
    tag = TagFilterField(DHCPv6Reservation)


class DHCPv6PDPoolFilterForm(NetBoxModelFilterSetForm):
    model = DHCPv6PDPool
    subnet_id = DynamicModelMultipleChoiceField(queryset=DHCPv6Subnet.objects.all(), required=False, label="Subnet")
    tag = TagFilterField(DHCPv6PDPool)


class DHCPv6PeerFilterForm(NetBoxModelFilterSetForm):
    model = DHCPv6Peer
    device_id = DynamicModelMultipleChoiceField(queryset=Device.objects.all(), required=False, label="Device")
    role = forms.MultipleChoiceField(choices=DHCPv6PeerRoleChoices, required=False)
    tag = TagFilterField(DHCPv6Peer)
