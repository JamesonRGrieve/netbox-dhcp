# SPDX-License-Identifier: AGPL-3.0-or-later
from __future__ import annotations

from typing import ClassVar

from dcim.api.serializers import DeviceSerializer
from netbox.api.serializers import NetBoxModelSerializer
from rest_framework import serializers

from ..models import (
    DHCPBootEntry,
    DHCPOption,
    DHCPReservation,
    DHCPScope,
    DHCPv6PDPool,
    DHCPv6Peer,
    DHCPv6Reservation,
    DHCPv6Subnet,
)


class DHCPScopeSerializer(NetBoxModelSerializer):
    url: serializers.HyperlinkedIdentityField = serializers.HyperlinkedIdentityField(
        view_name="plugins-api:netbox_dhcp-api:dhcpscope-detail"
    )
    device: DeviceSerializer = DeviceSerializer(nested=True)

    class Meta:
        model = DHCPScope
        fields = (
            "id",
            "url",
            "display",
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
            "custom_fields",
            "created",
            "last_updated",
        )
        brief_fields: ClassVar[tuple[str, ...]] = ("id", "url", "display", "device", "name")


class DHCPReservationSerializer(NetBoxModelSerializer):
    url: serializers.HyperlinkedIdentityField = serializers.HyperlinkedIdentityField(
        view_name="plugins-api:netbox_dhcp-api:dhcpreservation-detail"
    )
    scope: DHCPScopeSerializer = DHCPScopeSerializer(nested=True)

    class Meta:
        model = DHCPReservation
        fields: ClassVar[tuple[str, ...]] = (
            "id",
            "url",
            "display",
            "scope",
            "mac_address",
            "ip_address",
            "hostname",
            "description",
            "tags",
            "custom_fields",
            "created",
            "last_updated",
        )
        brief_fields: ClassVar[tuple[str, ...]] = ("id", "url", "display", "mac_address", "ip_address")


class DHCPOptionSerializer(NetBoxModelSerializer):
    url: serializers.HyperlinkedIdentityField = serializers.HyperlinkedIdentityField(
        view_name="plugins-api:netbox_dhcp-api:dhcpoption-detail"
    )
    scope: DHCPScopeSerializer = DHCPScopeSerializer(nested=True)

    class Meta:
        model = DHCPOption
        fields: ClassVar[tuple[str, ...]] = (
            "id",
            "url",
            "display",
            "scope",
            "number",
            "value",
            "tags",
            "custom_fields",
            "created",
            "last_updated",
        )
        brief_fields: ClassVar[tuple[str, ...]] = ("id", "url", "display", "number", "value")


class DHCPBootEntrySerializer(NetBoxModelSerializer):
    url: serializers.HyperlinkedIdentityField = serializers.HyperlinkedIdentityField(
        view_name="plugins-api:netbox_dhcp-api:dhcpbootentry-detail"
    )
    scope: DHCPScopeSerializer = DHCPScopeSerializer(nested=True)

    class Meta:
        model = DHCPBootEntry
        fields: ClassVar[tuple[str, ...]] = (
            "id",
            "url",
            "display",
            "scope",
            "client_arch",
            "boot_file",
            "tftp_server",
            "description",
            "tags",
            "custom_fields",
            "created",
            "last_updated",
        )
        brief_fields: ClassVar[tuple[str, ...]] = ("id", "url", "display", "client_arch", "boot_file")


class DHCPv6SubnetSerializer(NetBoxModelSerializer):
    url: serializers.HyperlinkedIdentityField = serializers.HyperlinkedIdentityField(
        view_name="plugins-api:netbox_dhcp-api:dhcpv6subnet-detail"
    )
    device: DeviceSerializer = DeviceSerializer(nested=True)

    class Meta:
        model = DHCPv6Subnet
        fields = (
            "id",
            "url",
            "display",
            "device",
            "name",
            "prefix",
            "interface_name",
            "pools",
            "dns_servers",
            "domain_search",
            "enabled",
            "tags",
            "custom_fields",
            "created",
            "last_updated",
        )
        brief_fields: ClassVar[tuple[str, ...]] = ("id", "url", "display", "device", "name")


class DHCPv6ReservationSerializer(NetBoxModelSerializer):
    url: serializers.HyperlinkedIdentityField = serializers.HyperlinkedIdentityField(
        view_name="plugins-api:netbox_dhcp-api:dhcpv6reservation-detail"
    )
    subnet: DHCPv6SubnetSerializer = DHCPv6SubnetSerializer(nested=True)

    class Meta:
        model = DHCPv6Reservation
        fields: ClassVar[tuple[str, ...]] = (
            "id",
            "url",
            "display",
            "subnet",
            "duid",
            "ip_address",
            "hostname",
            "description",
            "tags",
            "custom_fields",
            "created",
            "last_updated",
        )
        brief_fields: ClassVar[tuple[str, ...]] = ("id", "url", "display", "duid", "ip_address")


class DHCPv6PDPoolSerializer(NetBoxModelSerializer):
    url: serializers.HyperlinkedIdentityField = serializers.HyperlinkedIdentityField(
        view_name="plugins-api:netbox_dhcp-api:dhcpv6pdpool-detail"
    )
    subnet: DHCPv6SubnetSerializer = DHCPv6SubnetSerializer(nested=True)

    class Meta:
        model = DHCPv6PDPool
        fields: ClassVar[tuple[str, ...]] = (
            "id",
            "url",
            "display",
            "subnet",
            "prefix",
            "prefix_len",
            "delegated_len",
            "description",
            "tags",
            "custom_fields",
            "created",
            "last_updated",
        )
        brief_fields: ClassVar[tuple[str, ...]] = ("id", "url", "display", "prefix", "delegated_len")


class DHCPv6PeerSerializer(NetBoxModelSerializer):
    url: serializers.HyperlinkedIdentityField = serializers.HyperlinkedIdentityField(
        view_name="plugins-api:netbox_dhcp-api:dhcpv6peer-detail"
    )
    device: DeviceSerializer = DeviceSerializer(nested=True)
    # The HyperlinkedIdentityField above already owns the serializer's `url`, so the
    # model's own `url` (the peer control-channel) is exposed under `peer_url`.
    peer_url = serializers.CharField(source="url", max_length=255)

    class Meta:
        model = DHCPv6Peer
        fields: ClassVar[tuple[str, ...]] = (
            "id",
            "url",
            "display",
            "device",
            "name",
            "peer_url",
            "role",
            "tags",
            "custom_fields",
            "created",
            "last_updated",
        )
        brief_fields: ClassVar[tuple[str, ...]] = ("id", "url", "display", "device", "name")
