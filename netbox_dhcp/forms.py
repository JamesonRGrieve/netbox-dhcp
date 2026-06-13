# SPDX-License-Identifier: AGPL-3.0-or-later
from dcim.models import Device
from django import forms
from ipam.models import Prefix
from netbox.forms import NetBoxModelFilterSetForm, NetBoxModelForm
from utilities.forms.fields import (
    DynamicModelChoiceField, DynamicModelMultipleChoiceField, TagFilterField,
)
from utilities.forms.rendering import FieldSet
from .choices import DHCPBackendChoices
from .models import DHCPOption, DHCPReservation, DHCPScope


class DHCPScopeForm(NetBoxModelForm):
    device = DynamicModelChoiceField(queryset=Device.objects.all())
    prefix = DynamicModelChoiceField(queryset=Prefix.objects.all(), required=False)

    fieldsets = (
        FieldSet("device", "name", "interface_name", "prefix", "enabled", name="Scope"),
        FieldSet("range_start", "range_end", "gateway", name="Pool"),
        FieldSet("dns_servers", "domain_name", "default_lease_time", "max_lease_time", "backend", name="Options"),
        FieldSet("description", "tags", name="Misc"),
    )

    class Meta:
        model = DHCPScope
        fields = [
            "device", "name", "interface_name", "prefix", "range_start", "range_end", "gateway",
            "dns_servers", "domain_name", "default_lease_time", "max_lease_time", "backend",
            "enabled", "description", "tags",
        ]


class DHCPReservationForm(NetBoxModelForm):
    scope = DynamicModelChoiceField(queryset=DHCPScope.objects.all())

    class Meta:
        model = DHCPReservation
        fields = ["scope", "mac_address", "ip_address", "hostname", "description", "tags"]


class DHCPOptionForm(NetBoxModelForm):
    scope = DynamicModelChoiceField(queryset=DHCPScope.objects.all())

    class Meta:
        model = DHCPOption
        fields = ["scope", "number", "value", "tags"]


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
