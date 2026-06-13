# SPDX-License-Identifier: AGPL-3.0-or-later
import django_filters
from dcim.models import Device
from django.db.models import Q
from netbox.filtersets import NetBoxModelFilterSet
from .choices import DHCPBackendChoices
from .models import DHCPOption, DHCPReservation, DHCPScope


class DHCPScopeFilterSet(NetBoxModelFilterSet):
    device_id = django_filters.ModelMultipleChoiceFilter(
        field_name="device", queryset=Device.objects.all(), label="Device (ID)"
    )
    backend = django_filters.MultipleChoiceFilter(choices=DHCPBackendChoices)

    class Meta:
        model = DHCPScope
        fields = ["id", "name", "interface_name", "enabled", "domain_name"]

    def search(self, queryset, name, value):
        return queryset.filter(
            Q(name__icontains=value)
            | Q(interface_name__icontains=value)
            | Q(description__icontains=value)
            | Q(domain_name__icontains=value)
        )


class DHCPReservationFilterSet(NetBoxModelFilterSet):
    scope_id = django_filters.ModelMultipleChoiceFilter(
        field_name="scope", queryset=DHCPScope.objects.all(), label="Scope (ID)"
    )

    class Meta:
        model = DHCPReservation
        fields = ["id", "mac_address", "ip_address", "hostname"]

    def search(self, queryset, name, value):
        return queryset.filter(
            Q(mac_address__icontains=value) | Q(ip_address__icontains=value) | Q(hostname__icontains=value)
        )


class DHCPOptionFilterSet(NetBoxModelFilterSet):
    scope_id = django_filters.ModelMultipleChoiceFilter(
        field_name="scope", queryset=DHCPScope.objects.all(), label="Scope (ID)"
    )

    class Meta:
        model = DHCPOption
        fields = ["id", "number", "value"]

    def search(self, queryset, name, value):
        return queryset.filter(Q(value__icontains=value))
