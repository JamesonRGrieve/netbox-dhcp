# SPDX-License-Identifier: AGPL-3.0-or-later
"""FilterSet tests against a real DB (no mocks)."""
from django.test import TestCase
from utilities.testing import create_test_device
from netbox_dhcp.filtersets import DHCPOptionFilterSet, DHCPReservationFilterSet, DHCPScopeFilterSet
from netbox_dhcp.models import DHCPOption, DHCPReservation, DHCPScope


class DHCPScopeFilterSetTest(TestCase):
    queryset = DHCPScope.objects.all()

    @classmethod
    def setUpTestData(cls):
        cls.d1 = create_test_device("dhcp1")
        cls.d2 = create_test_device("dhcp2")
        DHCPScope.objects.create(device=cls.d1, name="HOME", interface_name="HOME_HOSTS",
                                 range_start="192.168.5.10", range_end="192.168.5.20", backend="isc")
        DHCPScope.objects.create(device=cls.d1, name="IOT", interface_name="IOT",
                                 range_start="192.168.4.10", range_end="192.168.4.20", backend="kea")
        DHCPScope.objects.create(device=cls.d2, name="LAB", range_start="192.168.9.10", range_end="192.168.9.20")

    def test_device_id(self):
        self.assertEqual(DHCPScopeFilterSet({"device_id": [self.d1.pk]}, self.queryset).qs.count(), 2)

    def test_backend(self):
        self.assertEqual(DHCPScopeFilterSet({"backend": ["isc"]}, self.queryset).qs.count(), 1)

    def test_search(self):
        self.assertEqual(DHCPScopeFilterSet({"q": "HOME_HOSTS"}, self.queryset).qs.count(), 1)


class DHCPReservationFilterSetTest(TestCase):
    queryset = DHCPReservation.objects.all()

    @classmethod
    def setUpTestData(cls):
        d = create_test_device("dhcp1")
        cls.s1 = DHCPScope.objects.create(device=d, name="A", range_start="192.168.5.10", range_end="192.168.5.250")
        cls.s2 = DHCPScope.objects.create(device=d, name="B", range_start="192.168.6.10", range_end="192.168.6.250")
        DHCPReservation.objects.create(scope=cls.s1, mac_address="aa:aa:aa:aa:aa:01", ip_address="192.168.5.11", hostname="nas")
        DHCPReservation.objects.create(scope=cls.s1, mac_address="aa:aa:aa:aa:aa:02", ip_address="192.168.5.12")
        DHCPReservation.objects.create(scope=cls.s2, mac_address="aa:aa:aa:aa:aa:03", ip_address="192.168.6.11")

    def test_scope_id(self):
        self.assertEqual(DHCPReservationFilterSet({"scope_id": [self.s1.pk]}, self.queryset).qs.count(), 2)

    def test_search(self):
        self.assertEqual(DHCPReservationFilterSet({"q": "nas"}, self.queryset).qs.count(), 1)


class DHCPOptionFilterSetTest(TestCase):
    queryset = DHCPOption.objects.all()

    @classmethod
    def setUpTestData(cls):
        d = create_test_device("dhcp1")
        cls.s1 = DHCPScope.objects.create(device=d, name="A", range_start="192.168.5.10", range_end="192.168.5.250")
        cls.s2 = DHCPScope.objects.create(device=d, name="B", range_start="192.168.6.10", range_end="192.168.6.250")
        DHCPOption.objects.create(scope=cls.s1, number=6, value="192.168.5.1")
        DHCPOption.objects.create(scope=cls.s1, number=15, value="lab.local")
        DHCPOption.objects.create(scope=cls.s2, number=6, value="192.168.6.1")

    def test_scope_id(self):
        self.assertEqual(DHCPOptionFilterSet({"scope_id": [self.s1.pk]}, self.queryset).qs.count(), 2)

    def test_search(self):
        self.assertEqual(DHCPOptionFilterSet({"q": "lab.local"}, self.queryset).qs.count(), 1)
