# SPDX-License-Identifier: AGPL-3.0-or-later
"""REST API CRUD tests against a real DB + real API client (no mocks)."""
from utilities.testing import APIViewTestCases, create_test_device
from netbox_dhcp.models import DHCPOption, DHCPReservation, DHCPScope


class _CRUD(
    APIViewTestCases.GetObjectViewTestCase,
    APIViewTestCases.ListObjectsViewTestCase,
    APIViewTestCases.CreateObjectViewTestCase,
    APIViewTestCases.UpdateObjectViewTestCase,
    APIViewTestCases.DeleteObjectViewTestCase,
):
    pass


class DHCPScopeAPITest(_CRUD):
    model = DHCPScope
    brief_fields = ["device", "display", "id", "name", "url"]
    bulk_update_data = {"enabled": False}

    @classmethod
    def setUpTestData(cls):
        device = create_test_device("dhcp1")
        DHCPScope.objects.bulk_create([
            DHCPScope(device=device, name="A", range_start="192.168.5.10", range_end="192.168.5.20"),
            DHCPScope(device=device, name="B", range_start="192.168.6.10", range_end="192.168.6.20"),
            DHCPScope(device=device, name="C", range_start="192.168.7.10", range_end="192.168.7.20"),
        ])
        cls.create_data = [
            {"device": device.pk, "name": "D", "range_start": "192.168.8.10", "range_end": "192.168.8.20"},
            {"device": device.pk, "name": "E", "range_start": "192.168.9.10", "range_end": "192.168.9.20", "backend": "kea"},
            {"device": device.pk, "name": "F", "range_start": "192.168.10.10", "range_end": "192.168.10.20", "gateway": "192.168.10.1"},
        ]


class DHCPReservationAPITest(_CRUD):
    model = DHCPReservation
    brief_fields = ["display", "id", "ip_address", "mac_address", "url"]
    bulk_update_data = {"hostname": "bulk"}

    @classmethod
    def setUpTestData(cls):
        d = create_test_device("dhcp1")
        scope = DHCPScope.objects.create(device=d, name="A", range_start="192.168.5.10", range_end="192.168.5.250")
        DHCPReservation.objects.bulk_create([
            DHCPReservation(scope=scope, mac_address="aa:aa:aa:aa:aa:01", ip_address="192.168.5.11"),
            DHCPReservation(scope=scope, mac_address="aa:aa:aa:aa:aa:02", ip_address="192.168.5.12"),
            DHCPReservation(scope=scope, mac_address="aa:aa:aa:aa:aa:03", ip_address="192.168.5.13"),
        ])
        cls.create_data = [
            {"scope": scope.pk, "mac_address": "bb:bb:bb:bb:bb:01", "ip_address": "192.168.5.21"},
            {"scope": scope.pk, "mac_address": "bb:bb:bb:bb:bb:02", "ip_address": "192.168.5.22", "hostname": "h2"},
            {"scope": scope.pk, "mac_address": "bb:bb:bb:bb:bb:03", "ip_address": "192.168.5.23"},
        ]


class DHCPOptionAPITest(_CRUD):
    model = DHCPOption
    brief_fields = ["display", "id", "number", "url", "value"]
    bulk_update_data = {"value": "bulk"}

    @classmethod
    def setUpTestData(cls):
        d = create_test_device("dhcp1")
        scope = DHCPScope.objects.create(device=d, name="A", range_start="192.168.5.10", range_end="192.168.5.250")
        DHCPOption.objects.bulk_create([
            DHCPOption(scope=scope, number=6, value="192.168.5.1"),
            DHCPOption(scope=scope, number=15, value="lab.local"),
            DHCPOption(scope=scope, number=3, value="192.168.5.1"),
        ])
        cls.create_data = [
            {"scope": scope.pk, "number": 42, "value": "192.168.5.2"},
            {"scope": scope.pk, "number": 66, "value": "tftp.lab"},
            {"scope": scope.pk, "number": 67, "value": "pxelinux.0"},
        ]
