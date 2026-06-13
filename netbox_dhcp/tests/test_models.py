# SPDX-License-Identifier: AGPL-3.0-or-later
"""Model tests against a real DB (no mocks): range validation, uniqueness, cascade."""
from django.core.exceptions import ValidationError
from django.db import transaction
from django.db.utils import IntegrityError
from django.test import TestCase
from utilities.testing import create_test_device
from netbox_dhcp.models import DHCPOption, DHCPReservation, DHCPScope


class DHCPScopeModelTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.device = create_test_device("dhcp1")

    def test_create_str_url(self):
        s = DHCPScope.objects.create(
            device=self.device, name="HOME", range_start="192.168.5.130", range_end="192.168.5.190"
        )
        self.assertEqual(str(s), f"{self.device}: HOME")
        self.assertIn("/plugins/dhcp/scopes/", s.get_absolute_url())

    def test_clean_rejects_reversed_range(self):
        s = DHCPScope(device=self.device, name="X", range_start="192.168.5.190", range_end="192.168.5.130")
        with self.assertRaises(ValidationError):
            s.clean()

    def test_clean_rejects_mixed_version(self):
        s = DHCPScope(device=self.device, name="Y", range_start="192.168.5.1", range_end="fe80::1")
        with self.assertRaises(ValidationError):
            s.clean()

    def test_unique_device_name(self):
        DHCPScope.objects.create(device=self.device, name="HOME", range_start="192.168.5.130", range_end="192.168.5.190")
        with self.assertRaises(IntegrityError), transaction.atomic():
            DHCPScope.objects.create(device=self.device, name="HOME", range_start="192.168.6.10", range_end="192.168.6.20")


class DHCPReservationModelTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        d = create_test_device("dhcp1")
        cls.scope = DHCPScope.objects.create(device=d, name="HOME", range_start="192.168.5.130", range_end="192.168.5.190")

    def test_create_and_unique_mac(self):
        DHCPReservation.objects.create(scope=self.scope, mac_address="aa:bb:cc:dd:ee:ff", ip_address="192.168.5.5")
        with self.assertRaises(IntegrityError), transaction.atomic():
            DHCPReservation.objects.create(scope=self.scope, mac_address="aa:bb:cc:dd:ee:ff", ip_address="192.168.5.6")

    def test_cascade_from_scope(self):
        r = DHCPReservation.objects.create(scope=self.scope, mac_address="11:22:33:44:55:66", ip_address="192.168.5.7")
        pk = r.pk
        self.scope.delete()
        self.assertFalse(DHCPReservation.objects.filter(pk=pk).exists())


class DHCPOptionModelTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        d = create_test_device("dhcp1")
        cls.scope = DHCPScope.objects.create(device=d, name="HOME", range_start="192.168.5.130", range_end="192.168.5.190")

    def test_unique_number(self):
        DHCPOption.objects.create(scope=self.scope, number=6, value="192.168.5.1")
        with self.assertRaises(IntegrityError), transaction.atomic():
            DHCPOption.objects.create(scope=self.scope, number=6, value="x")

    def test_cascade_from_scope(self):
        o = DHCPOption.objects.create(scope=self.scope, number=15, value="lab.local")
        pk = o.pk
        self.scope.delete()
        self.assertFalse(DHCPOption.objects.filter(pk=pk).exists())
