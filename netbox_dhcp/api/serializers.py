# SPDX-License-Identifier: AGPL-3.0-or-later
from dcim.api.serializers import DeviceSerializer
from netbox.api.serializers import NetBoxModelSerializer
from rest_framework import serializers
from ..models import DHCPOption, DHCPReservation, DHCPScope


class DHCPScopeSerializer(NetBoxModelSerializer):
    url = serializers.HyperlinkedIdentityField(view_name="plugins-api:netbox_dhcp-api:dhcpscope-detail")
    device = DeviceSerializer(nested=True)

    class Meta:
        model = DHCPScope
        fields = [
            "id", "url", "display", "device", "name", "interface_name", "prefix", "range_start",
            "range_end", "gateway", "dns_servers", "domain_name", "default_lease_time",
            "max_lease_time", "backend", "enabled", "description",
            "tags", "custom_fields", "created", "last_updated",
        ]
        brief_fields = ["id", "url", "display", "device", "name"]


class DHCPReservationSerializer(NetBoxModelSerializer):
    url = serializers.HyperlinkedIdentityField(view_name="plugins-api:netbox_dhcp-api:dhcpreservation-detail")
    scope = DHCPScopeSerializer(nested=True)

    class Meta:
        model = DHCPReservation
        fields = [
            "id", "url", "display", "scope", "mac_address", "ip_address", "hostname", "description",
            "tags", "custom_fields", "created", "last_updated",
        ]
        brief_fields = ["id", "url", "display", "mac_address", "ip_address"]


class DHCPOptionSerializer(NetBoxModelSerializer):
    url = serializers.HyperlinkedIdentityField(view_name="plugins-api:netbox_dhcp-api:dhcpoption-detail")
    scope = DHCPScopeSerializer(nested=True)

    class Meta:
        model = DHCPOption
        fields = [
            "id", "url", "display", "scope", "number", "value",
            "tags", "custom_fields", "created", "last_updated",
        ]
        brief_fields = ["id", "url", "display", "number", "value"]
