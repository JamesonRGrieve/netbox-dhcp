# SPDX-License-Identifier: AGPL-3.0-or-later
"""Model tests against a real DB (no mocks): range validation, uniqueness, cascade."""

from __future__ import annotations

from dcim.models import Device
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
    device: Device

    @classmethod
    def setUpTestData(cls) -> None:
        cls.device = create_test_device("dhcp1")

    def test_create_str_url(self) -> None:
        s = DHCPScope.objects.create(
            device=self.device, name="HOME", range_start="192.168.5.130", range_end="192.168.5.190"
        )
        self.assertEqual(str(s), f"{self.device}: HOME")
        self.assertIn("/plugins/dhcp/scopes/", s.get_absolute_url())

    def test_clean_rejects_reversed_range(self) -> None:
        s = DHCPScope(device=self.device, name="X", range_start="192.168.5.190", range_end="192.168.5.130")
        with self.assertRaises(ValidationError):
            s.clean()

    def test_clean_rejects_mixed_version(self) -> None:
        s = DHCPScope(device=self.device, name="Y", range_start="192.168.5.1", range_end="fe80::1")
        with self.assertRaises(ValidationError):
            s.clean()

    def test_clean_ignores_unparseable_range(self) -> None:
        s = DHCPScope(device=self.device, name="Z", range_start="not-an-ip", range_end="192.168.5.130")
        s.clean()

    def test_clean_ignores_blank_range(self) -> None:
        s = DHCPScope(device=self.device, name="W", range_start="", range_end="")
        s.clean()

    def test_unique_device_name(self) -> None:
        DHCPScope.objects.create(
            device=self.device, name="HOME", range_start="192.168.5.130", range_end="192.168.5.190"
        )
        with self.assertRaises(IntegrityError), transaction.atomic():
            DHCPScope.objects.create(
                device=self.device, name="HOME", range_start="192.168.6.10", range_end="192.168.6.20"
            )


class DHCPReservationModelTest(TestCase):
    scope: DHCPScope

    @classmethod
    def setUpTestData(cls) -> None:
        d = create_test_device("dhcp1")
        cls.scope = DHCPScope.objects.create(
            device=d, name="HOME", range_start="192.168.5.130", range_end="192.168.5.190"
        )

    def test_create_and_unique_mac(self) -> None:
        r = DHCPReservation.objects.create(scope=self.scope, mac_address="aa:bb:cc:dd:ee:ff", ip_address="192.168.5.5")
        self.assertIn("/plugins/dhcp/reservations/", r.get_absolute_url())
        with self.assertRaises(IntegrityError), transaction.atomic():
            DHCPReservation.objects.create(scope=self.scope, mac_address="aa:bb:cc:dd:ee:ff", ip_address="192.168.5.6")

    def test_cascade_from_scope(self) -> None:
        r = DHCPReservation.objects.create(scope=self.scope, mac_address="11:22:33:44:55:66", ip_address="192.168.5.7")
        pk = r.pk
        self.scope.delete()
        self.assertFalse(DHCPReservation.objects.filter(pk=pk).exists())


class DHCPOptionModelTest(TestCase):
    scope: DHCPScope

    @classmethod
    def setUpTestData(cls) -> None:
        d = create_test_device("dhcp1")
        cls.scope = DHCPScope.objects.create(
            device=d, name="HOME", range_start="192.168.5.130", range_end="192.168.5.190"
        )

    def test_unique_number(self) -> None:
        o = DHCPOption.objects.create(scope=self.scope, number=6, value="192.168.5.1")
        self.assertIn("/plugins/dhcp/options/", o.get_absolute_url())
        with self.assertRaises(IntegrityError), transaction.atomic():
            DHCPOption.objects.create(scope=self.scope, number=6, value="x")

    def test_cascade_from_scope(self) -> None:
        o = DHCPOption.objects.create(scope=self.scope, number=15, value="lab.local")
        pk = o.pk
        self.scope.delete()
        self.assertFalse(DHCPOption.objects.filter(pk=pk).exists())


class DHCPBootEntryModelTest(TestCase):
    scope: DHCPScope

    @classmethod
    def setUpTestData(cls) -> None:
        d = create_test_device("dhcp1")
        cls.scope = DHCPScope.objects.create(
            device=d, name="HOME", range_start="192.168.5.130", range_end="192.168.5.190"
        )

    def test_create_str_url(self) -> None:
        b = DHCPBootEntry.objects.create(scope=self.scope, client_arch=7, boot_file="grubx64.efi")
        self.assertEqual(str(b), "arch 7 -> grubx64.efi")
        self.assertIn("/plugins/dhcp/boot-entries/", b.get_absolute_url())

    def test_unique_scope_arch(self) -> None:
        DHCPBootEntry.objects.create(scope=self.scope, client_arch=0, boot_file="netboot.xyz.kpxe")
        with self.assertRaises(IntegrityError), transaction.atomic():
            DHCPBootEntry.objects.create(scope=self.scope, client_arch=0, boot_file="pxelinux.0")

    def test_cascade_from_scope(self) -> None:
        b = DHCPBootEntry.objects.create(scope=self.scope, client_arch=9, boot_file="grubx64.efi")
        pk = b.pk
        self.scope.delete()
        self.assertFalse(DHCPBootEntry.objects.filter(pk=pk).exists())


class DHCPv6SubnetModelTest(TestCase):
    device: Device

    @classmethod
    def setUpTestData(cls) -> None:
        cls.device = create_test_device("dhcp1")

    def test_create_str_url(self) -> None:
        s = DHCPv6Subnet.objects.create(device=self.device, name="HOME6")
        self.assertEqual(str(s), f"{self.device}: HOME6")
        self.assertIn("/plugins/dhcp/dhcpv6-subnets/", s.get_absolute_url())

    def test_unique_device_name(self) -> None:
        DHCPv6Subnet.objects.create(device=self.device, name="HOME6")
        with self.assertRaises(IntegrityError), transaction.atomic():
            DHCPv6Subnet.objects.create(device=self.device, name="HOME6")


class DHCPv6ReservationModelTest(TestCase):
    subnet: DHCPv6Subnet

    @classmethod
    def setUpTestData(cls) -> None:
        d = create_test_device("dhcp1")
        cls.subnet = DHCPv6Subnet.objects.create(device=d, name="HOME6")

    def test_create_str_and_unique_duid(self) -> None:
        r = DHCPv6Reservation.objects.create(subnet=self.subnet, duid="00:01:00:01:aa", ip_address="fd00:92:d::5")
        self.assertEqual(str(r), "00:01:00:01:aa -> fd00:92:d::5")
        self.assertIn("/plugins/dhcp/dhcpv6-reservations/", r.get_absolute_url())
        with self.assertRaises(IntegrityError), transaction.atomic():
            DHCPv6Reservation.objects.create(subnet=self.subnet, duid="00:01:00:01:aa", ip_address="fd00:92:d::6")

    def test_cascade_from_subnet(self) -> None:
        r = DHCPv6Reservation.objects.create(subnet=self.subnet, duid="00:01:00:01:bb", ip_address="fd00:92:d::7")
        pk = r.pk
        self.subnet.delete()
        self.assertFalse(DHCPv6Reservation.objects.filter(pk=pk).exists())


class DHCPv6PDPoolModelTest(TestCase):
    subnet: DHCPv6Subnet

    @classmethod
    def setUpTestData(cls) -> None:
        d = create_test_device("dhcp1")
        cls.subnet = DHCPv6Subnet.objects.create(device=d, name="HOME6")

    def test_create_str_url(self) -> None:
        p = DHCPv6PDPool.objects.create(subnet=self.subnet, prefix="fd00:92:d::/56", prefix_len=56, delegated_len=64)
        self.assertEqual(str(p), "fd00:92:d::/56 (64)")
        self.assertIn("/plugins/dhcp/dhcpv6-pd-pools/", p.get_absolute_url())

    def test_cascade_from_subnet(self) -> None:
        p = DHCPv6PDPool.objects.create(subnet=self.subnet, prefix="fd00:92:e::/56", prefix_len=56, delegated_len=64)
        pk = p.pk
        self.subnet.delete()
        self.assertFalse(DHCPv6PDPool.objects.filter(pk=pk).exists())


class DHCPv6PeerModelTest(TestCase):
    device: Device

    @classmethod
    def setUpTestData(cls) -> None:
        cls.device = create_test_device("dhcp1")

    def test_create_str_url_default_role(self) -> None:
        p = DHCPv6Peer.objects.create(device=self.device, name="ha1", url="https://[fd00::1]:8000/")
        self.assertEqual(str(p), f"{self.device}: ha1")
        self.assertEqual(p.role, "primary")
        self.assertIn("/plugins/dhcp/dhcpv6-peers/", p.get_absolute_url())

    def test_unique_device_name(self) -> None:
        DHCPv6Peer.objects.create(device=self.device, name="ha1", url="https://[fd00::1]:8000/")
        with self.assertRaises(IntegrityError), transaction.atomic():
            DHCPv6Peer.objects.create(device=self.device, name="ha1", url="https://[fd00::2]:8000/")
