# SPDX-License-Identifier: AGPL-3.0-or-later
"""Model tests against a real DB (no mocks): range validation, uniqueness, cascade."""

from django.core.exceptions import ValidationError
from django.db import transaction
from django.db.utils import IntegrityError
from django.test import TestCase
from utilities.testing import create_test_device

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
        DHCPScope.objects.create(
            device=self.device, name="HOME", range_start="192.168.5.130", range_end="192.168.5.190"
        )
        with self.assertRaises(IntegrityError), transaction.atomic():
            DHCPScope.objects.create(
                device=self.device, name="HOME", range_start="192.168.6.10", range_end="192.168.6.20"
            )


class DHCPReservationModelTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        d = create_test_device("dhcp1")
        cls.scope = DHCPScope.objects.create(
            device=d, name="HOME", range_start="192.168.5.130", range_end="192.168.5.190"
        )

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
        cls.scope = DHCPScope.objects.create(
            device=d, name="HOME", range_start="192.168.5.130", range_end="192.168.5.190"
        )

    def test_unique_number(self):
        DHCPOption.objects.create(scope=self.scope, number=6, value="192.168.5.1")
        with self.assertRaises(IntegrityError), transaction.atomic():
            DHCPOption.objects.create(scope=self.scope, number=6, value="x")

    def test_cascade_from_scope(self):
        o = DHCPOption.objects.create(scope=self.scope, number=15, value="lab.local")
        pk = o.pk
        self.scope.delete()
        self.assertFalse(DHCPOption.objects.filter(pk=pk).exists())


class DHCPBootEntryModelTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        d = create_test_device("dhcp1")
        cls.scope = DHCPScope.objects.create(
            device=d, name="HOME", range_start="192.168.5.130", range_end="192.168.5.190"
        )

    def test_create_str_url(self):
        b = DHCPBootEntry.objects.create(scope=self.scope, client_arch=7, boot_file="grubx64.efi")
        self.assertEqual(str(b), "arch 7 -> grubx64.efi")
        self.assertIn("/plugins/dhcp/boot-entries/", b.get_absolute_url())

    def test_unique_scope_arch(self):
        DHCPBootEntry.objects.create(scope=self.scope, client_arch=0, boot_file="netboot.xyz.kpxe")
        with self.assertRaises(IntegrityError), transaction.atomic():
            DHCPBootEntry.objects.create(scope=self.scope, client_arch=0, boot_file="pxelinux.0")

    def test_cascade_from_scope(self):
        b = DHCPBootEntry.objects.create(scope=self.scope, client_arch=9, boot_file="grubx64.efi")
        pk = b.pk
        self.scope.delete()
        self.assertFalse(DHCPBootEntry.objects.filter(pk=pk).exists())


class DHCPv6SubnetModelTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.device = create_test_device("dhcp1")

    def test_create_str_url(self):
        s = DHCPv6Subnet.objects.create(device=self.device, name="HOME6")
        self.assertEqual(str(s), f"{self.device}: HOME6")
        self.assertIn("/plugins/dhcp/dhcpv6-subnets/", s.get_absolute_url())

    def test_unique_device_name(self):
        DHCPv6Subnet.objects.create(device=self.device, name="HOME6")
        with self.assertRaises(IntegrityError), transaction.atomic():
            DHCPv6Subnet.objects.create(device=self.device, name="HOME6")


class DHCPv6ReservationModelTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        d = create_test_device("dhcp1")
        cls.subnet = DHCPv6Subnet.objects.create(device=d, name="HOME6")

    def test_create_str_and_unique_duid(self):
        r = DHCPv6Reservation.objects.create(subnet=self.subnet, duid="00:01:00:01:aa", ip_address="fd00:92:d::5")
        self.assertEqual(str(r), "00:01:00:01:aa -> fd00:92:d::5")
        with self.assertRaises(IntegrityError), transaction.atomic():
            DHCPv6Reservation.objects.create(subnet=self.subnet, duid="00:01:00:01:aa", ip_address="fd00:92:d::6")

    def test_cascade_from_subnet(self):
        r = DHCPv6Reservation.objects.create(subnet=self.subnet, duid="00:01:00:01:bb", ip_address="fd00:92:d::7")
        pk = r.pk
        self.subnet.delete()
        self.assertFalse(DHCPv6Reservation.objects.filter(pk=pk).exists())


class DHCPv6PDPoolModelTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        d = create_test_device("dhcp1")
        cls.subnet = DHCPv6Subnet.objects.create(device=d, name="HOME6")

    def test_create_str_url(self):
        p = DHCPv6PDPool.objects.create(subnet=self.subnet, prefix="fd00:92:d::/56", prefix_len=56, delegated_len=64)
        self.assertEqual(str(p), "fd00:92:d::/56 (64)")
        self.assertIn("/plugins/dhcp/dhcpv6-pd-pools/", p.get_absolute_url())

    def test_cascade_from_subnet(self):
        p = DHCPv6PDPool.objects.create(subnet=self.subnet, prefix="fd00:92:e::/56", prefix_len=56, delegated_len=64)
        pk = p.pk
        self.subnet.delete()
        self.assertFalse(DHCPv6PDPool.objects.filter(pk=pk).exists())


class DHCPv6PeerModelTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.device = create_test_device("dhcp1")

    def test_create_str_url_default_role(self):
        p = DHCPv6Peer.objects.create(device=self.device, name="ha1", url="https://[fd00::1]:8000/")
        self.assertEqual(str(p), f"{self.device}: ha1")
        self.assertEqual(p.role, "primary")
        self.assertIn("/plugins/dhcp/dhcpv6-peers/", p.get_absolute_url())

    def test_unique_device_name(self):
        DHCPv6Peer.objects.create(device=self.device, name="ha1", url="https://[fd00::1]:8000/")
        with self.assertRaises(IntegrityError), transaction.atomic():
            DHCPv6Peer.objects.create(device=self.device, name="ha1", url="https://[fd00::2]:8000/")
