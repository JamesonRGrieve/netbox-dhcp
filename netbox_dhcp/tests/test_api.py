# SPDX-License-Identifier: AGPL-3.0-or-later
"""REST API CRUD tests against a real DB + real API client (no mocks)."""

from __future__ import annotations

import unittest
from typing import Any, ClassVar

from django.db.models import Model
from utilities.testing import APIViewTestCases, create_test_device

from netbox_dhcp.models import (
    DHCPBootEntry,
    DHCPOption,
    DHCPReservation,
    DHCPScope,
    DHCPv6PDPool,
    DHCPv6Peer,
    DHCPv6Reservation,
    DHCPv6Subnet,
)


class _CRUD(
    APIViewTestCases.GetObjectViewTestCase,
    APIViewTestCases.ListObjectsViewTestCase,
    APIViewTestCases.CreateObjectViewTestCase,
    APIViewTestCases.UpdateObjectViewTestCase,
    APIViewTestCases.DeleteObjectViewTestCase,
):
    # Plugin API views register under the `plugins-api:<app_label>-api` namespace; without this
    # override the test base reverses `<app_label>-api:…` (no `plugins-api` prefix) and every test
    # fails with NoReverseMatch. See utilities/testing/api.py.
    view_namespace: ClassVar[str] = "plugins-api:netbox_dhcp"

    @classmethod
    def setUpClass(cls) -> None:
        if cls is _CRUD:
            raise unittest.SkipTest("abstract API test base")
        super().setUpClass()


class DHCPScopeAPITest(_CRUD):
    model: type[Model] = DHCPScope
    create_data: ClassVar[Any]
    brief_fields: ClassVar[Any] = ["device", "display", "id", "name", "url"]
    bulk_update_data: ClassVar[Any] = {"enabled": False}

    @classmethod
    def setUpTestData(cls) -> None:
        device = create_test_device("dhcp1")
        DHCPScope.objects.bulk_create(
            [
                DHCPScope(device=device, name="A", range_start="192.168.5.10", range_end="192.168.5.20"),
                DHCPScope(device=device, name="B", range_start="192.168.6.10", range_end="192.168.6.20"),
                DHCPScope(device=device, name="C", range_start="192.168.7.10", range_end="192.168.7.20"),
            ]
        )
        cls.create_data = [
            {"device": device.pk, "name": "D", "range_start": "192.168.8.10", "range_end": "192.168.8.20"},
            {
                "device": device.pk,
                "name": "E",
                "range_start": "192.168.9.10",
                "range_end": "192.168.9.20",
                "backend": "kea",
            },
            {
                "device": device.pk,
                "name": "F",
                "range_start": "192.168.10.10",
                "range_end": "192.168.10.20",
                "gateway": "192.168.10.1",
            },
        ]


class DHCPReservationAPITest(_CRUD):
    model: type[Model] = DHCPReservation
    create_data: ClassVar[Any]
    brief_fields: ClassVar[Any] = ["display", "id", "ip_address", "mac_address", "url"]
    bulk_update_data: ClassVar[Any] = {"hostname": "bulk"}

    @classmethod
    def setUpTestData(cls) -> None:
        d = create_test_device("dhcp1")
        scope = DHCPScope.objects.create(device=d, name="A", range_start="192.168.5.10", range_end="192.168.5.250")
        DHCPReservation.objects.bulk_create(
            [
                DHCPReservation(scope=scope, mac_address="aa:aa:aa:aa:aa:01", ip_address="192.168.5.11"),
                DHCPReservation(scope=scope, mac_address="aa:aa:aa:aa:aa:02", ip_address="192.168.5.12"),
                DHCPReservation(scope=scope, mac_address="aa:aa:aa:aa:aa:03", ip_address="192.168.5.13"),
            ]
        )
        cls.create_data = [
            {"scope": scope.pk, "mac_address": "bb:bb:bb:bb:bb:01", "ip_address": "192.168.5.21"},
            {"scope": scope.pk, "mac_address": "bb:bb:bb:bb:bb:02", "ip_address": "192.168.5.22", "hostname": "h2"},
            {"scope": scope.pk, "mac_address": "bb:bb:bb:bb:bb:03", "ip_address": "192.168.5.23"},
        ]


class DHCPOptionAPITest(_CRUD):
    model: type[Model] = DHCPOption
    create_data: ClassVar[Any]
    brief_fields: ClassVar[Any] = ["display", "id", "number", "url", "value"]
    bulk_update_data: ClassVar[Any] = {"value": "bulk"}

    @classmethod
    def setUpTestData(cls) -> None:
        d = create_test_device("dhcp1")
        scope = DHCPScope.objects.create(device=d, name="A", range_start="192.168.5.10", range_end="192.168.5.250")
        DHCPOption.objects.bulk_create(
            [
                DHCPOption(scope=scope, number=6, value="192.168.5.1"),
                DHCPOption(scope=scope, number=15, value="lab.local"),
                DHCPOption(scope=scope, number=3, value="192.168.5.1"),
            ]
        )
        cls.create_data = [
            {"scope": scope.pk, "number": 42, "value": "192.168.5.2"},
            {"scope": scope.pk, "number": 66, "value": "tftp.lab"},
            {"scope": scope.pk, "number": 67, "value": "pxelinux.0"},
        ]


class DHCPBootEntryAPITest(_CRUD):
    model: type[Model] = DHCPBootEntry
    create_data: ClassVar[Any]
    brief_fields: ClassVar[Any] = ["boot_file", "client_arch", "display", "id", "url"]
    bulk_update_data: ClassVar[Any] = {"tftp_server": "10.0.0.9"}

    @classmethod
    def setUpTestData(cls) -> None:
        d = create_test_device("dhcp1")
        scope = DHCPScope.objects.create(device=d, name="A", range_start="192.168.5.10", range_end="192.168.5.250")
        DHCPBootEntry.objects.bulk_create(
            [
                DHCPBootEntry(scope=scope, client_arch=0, boot_file="netboot.xyz.kpxe"),
                DHCPBootEntry(scope=scope, client_arch=6, boot_file="grubia32.efi"),
                DHCPBootEntry(scope=scope, client_arch=7, boot_file="grubx64.efi"),
            ]
        )
        cls.create_data = [
            {"scope": scope.pk, "client_arch": 9, "boot_file": "grubx64.efi"},
            {"scope": scope.pk, "client_arch": 11, "boot_file": "grubaa64.efi", "tftp_server": "10.0.0.9"},
            {"scope": scope.pk, "client_arch": 2, "boot_file": "boot/x86/wdsnbp.com"},
        ]


class DHCPv6SubnetAPITest(_CRUD):
    model: type[Model] = DHCPv6Subnet
    create_data: ClassVar[Any]
    brief_fields: ClassVar[Any] = ["device", "display", "id", "name", "url"]
    bulk_update_data: ClassVar[Any] = {"enabled": False}

    @classmethod
    def setUpTestData(cls) -> None:
        device = create_test_device("dhcp1")
        DHCPv6Subnet.objects.bulk_create(
            [
                DHCPv6Subnet(device=device, name="A6"),
                DHCPv6Subnet(device=device, name="B6"),
                DHCPv6Subnet(device=device, name="C6"),
            ]
        )
        cls.create_data = [
            {"device": device.pk, "name": "D6"},
            {"device": device.pk, "name": "E6", "dns_servers": "fd00::1"},
            {"device": device.pk, "name": "F6", "interface_name": "HOME_HOSTS", "enabled": False},
        ]


class DHCPv6ReservationAPITest(_CRUD):
    model: type[Model] = DHCPv6Reservation
    create_data: ClassVar[Any]
    brief_fields: ClassVar[Any] = ["display", "duid", "id", "ip_address", "url"]
    bulk_update_data: ClassVar[Any] = {"hostname": "bulk"}

    @classmethod
    def setUpTestData(cls) -> None:
        d = create_test_device("dhcp1")
        subnet = DHCPv6Subnet.objects.create(device=d, name="A6")
        DHCPv6Reservation.objects.bulk_create(
            [
                DHCPv6Reservation(subnet=subnet, duid="00:01:aa:01", ip_address="fd00:92:d::11"),
                DHCPv6Reservation(subnet=subnet, duid="00:01:aa:02", ip_address="fd00:92:d::12"),
                DHCPv6Reservation(subnet=subnet, duid="00:01:aa:03", ip_address="fd00:92:d::13"),
            ]
        )
        cls.create_data = [
            {"subnet": subnet.pk, "duid": "00:01:bb:01", "ip_address": "fd00:92:d::21"},
            {"subnet": subnet.pk, "duid": "00:01:bb:02", "ip_address": "fd00:92:d::22", "hostname": "h2"},
            {"subnet": subnet.pk, "duid": "00:01:bb:03", "ip_address": "fd00:92:d::23"},
        ]


class DHCPv6PDPoolAPITest(_CRUD):
    model: type[Model] = DHCPv6PDPool
    create_data: ClassVar[Any]
    brief_fields: ClassVar[Any] = ["delegated_len", "display", "id", "prefix", "url"]
    bulk_update_data: ClassVar[Any] = {"delegated_len": 60}

    @classmethod
    def setUpTestData(cls) -> None:
        d = create_test_device("dhcp1")
        subnet = DHCPv6Subnet.objects.create(device=d, name="A6")
        DHCPv6PDPool.objects.bulk_create(
            [
                DHCPv6PDPool(subnet=subnet, prefix="fd00:92:d::/56", prefix_len=56, delegated_len=64),
                DHCPv6PDPool(subnet=subnet, prefix="fd00:92:e::/56", prefix_len=56, delegated_len=64),
                DHCPv6PDPool(subnet=subnet, prefix="fd00:92:f::/56", prefix_len=56, delegated_len=64),
            ]
        )
        cls.create_data = [
            {"subnet": subnet.pk, "prefix": "fd00:93:a::/56", "prefix_len": 56, "delegated_len": 64},
            {"subnet": subnet.pk, "prefix": "fd00:93:b::/56", "prefix_len": 56, "delegated_len": 60},
            {"subnet": subnet.pk, "prefix": "fd00:93:c::/48", "prefix_len": 48, "delegated_len": 56},
        ]


class DHCPv6PeerAPITest(_CRUD):
    model: type[Model] = DHCPv6Peer
    create_data: ClassVar[Any]
    brief_fields: ClassVar[Any] = ["device", "display", "id", "name", "url"]
    bulk_update_data: ClassVar[Any] = {"role": "backup"}

    @classmethod
    def setUpTestData(cls) -> None:
        device = create_test_device("dhcp1")
        DHCPv6Peer.objects.bulk_create(
            [
                DHCPv6Peer(device=device, name="ha1", url="https://[fd00::1]:8000/"),
                DHCPv6Peer(device=device, name="ha2", url="https://[fd00::2]:8000/", role="secondary"),
                DHCPv6Peer(device=device, name="ha3", url="https://[fd00::3]:8000/", role="standby"),
            ]
        )
        cls.create_data = [
            {"device": device.pk, "name": "ha4", "peer_url": "https://[fd00::4]:8000/"},
            {"device": device.pk, "name": "ha5", "peer_url": "https://[fd00::5]:8000/", "role": "secondary"},
            {"device": device.pk, "name": "ha6", "peer_url": "https://[fd00::6]:8000/", "role": "backup"},
        ]
