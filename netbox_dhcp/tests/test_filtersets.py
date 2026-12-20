# SPDX-License-Identifier: AGPL-3.0-or-later
"""FilterSet tests against a real DB (no mocks)."""

from __future__ import annotations

from dcim.models import Device
from django.test import TestCase
from utilities.querysets import RestrictedQuerySet
from utilities.testing import create_test_device

from netbox_dhcp.filtersets import (
    DHCPBootEntryFilterSet,
    DHCPOptionFilterSet,
    DHCPReservationFilterSet,
    DHCPScopeFilterSet,
    DHCPv6PDPoolFilterSet,
    DHCPv6PeerFilterSet,
    DHCPv6ReservationFilterSet,
    DHCPv6SubnetFilterSet,
)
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


class DHCPScopeFilterSetTest(TestCase):
    d1: Device
    d2: Device

    queryset: RestrictedQuerySet[DHCPScope, DHCPScope] = DHCPScope.objects.all()

    @classmethod
    def setUpTestData(cls) -> None:
        cls.d1 = create_test_device("dhcp1")
        cls.d2 = create_test_device("dhcp2")
        DHCPScope.objects.create(
            device=cls.d1,
            name="HOME",
            interface_name="HOME_HOSTS",
            range_start="192.168.5.10",
            range_end="192.168.5.20",
            backend="isc",
        )
        DHCPScope.objects.create(
            device=cls.d1,
            name="IOT",
            interface_name="IOT",
            range_start="192.168.4.10",
            range_end="192.168.4.20",
            backend="kea",
        )
        DHCPScope.objects.create(device=cls.d2, name="LAB", range_start="192.168.9.10", range_end="192.168.9.20")

    def test_device_id(self) -> None:
        self.assertEqual(DHCPScopeFilterSet({"device_id": [self.d1.pk]}, self.queryset).qs.count(), 2)

    def test_backend(self) -> None:
        self.assertEqual(DHCPScopeFilterSet({"backend": ["isc"]}, self.queryset).qs.count(), 1)

    def test_search(self) -> None:
        self.assertEqual(DHCPScopeFilterSet({"q": "HOME_HOSTS"}, self.queryset).qs.count(), 1)


class DHCPReservationFilterSetTest(TestCase):
    s1: DHCPScope
    s2: DHCPScope

    queryset: RestrictedQuerySet[DHCPReservation, DHCPReservation] = DHCPReservation.objects.all()

    @classmethod
    def setUpTestData(cls) -> None:
        d = create_test_device("dhcp1")
        cls.s1 = DHCPScope.objects.create(device=d, name="A", range_start="192.168.5.10", range_end="192.168.5.250")
        cls.s2 = DHCPScope.objects.create(device=d, name="B", range_start="192.168.6.10", range_end="192.168.6.250")
        DHCPReservation.objects.create(
            scope=cls.s1, mac_address="aa:aa:aa:aa:aa:01", ip_address="192.168.5.11", hostname="nas"
        )
        DHCPReservation.objects.create(scope=cls.s1, mac_address="aa:aa:aa:aa:aa:02", ip_address="192.168.5.12")
        DHCPReservation.objects.create(scope=cls.s2, mac_address="aa:aa:aa:aa:aa:03", ip_address="192.168.6.11")

    def test_scope_id(self) -> None:
        self.assertEqual(DHCPReservationFilterSet({"scope_id": [self.s1.pk]}, self.queryset).qs.count(), 2)

    def test_search(self) -> None:
        self.assertEqual(DHCPReservationFilterSet({"q": "nas"}, self.queryset).qs.count(), 1)


class DHCPOptionFilterSetTest(TestCase):
    s1: DHCPScope
    s2: DHCPScope

    queryset: RestrictedQuerySet[DHCPOption, DHCPOption] = DHCPOption.objects.all()

    @classmethod
    def setUpTestData(cls) -> None:
        d = create_test_device("dhcp1")
        cls.s1 = DHCPScope.objects.create(device=d, name="A", range_start="192.168.5.10", range_end="192.168.5.250")
        cls.s2 = DHCPScope.objects.create(device=d, name="B", range_start="192.168.6.10", range_end="192.168.6.250")
        DHCPOption.objects.create(scope=cls.s1, number=6, value="192.168.5.1")
        DHCPOption.objects.create(scope=cls.s1, number=15, value="lab.local")
        DHCPOption.objects.create(scope=cls.s2, number=6, value="192.168.6.1")

    def test_scope_id(self) -> None:
        self.assertEqual(DHCPOptionFilterSet({"scope_id": [self.s1.pk]}, self.queryset).qs.count(), 2)

    def test_search(self) -> None:
        self.assertEqual(DHCPOptionFilterSet({"q": "lab.local"}, self.queryset).qs.count(), 1)


class DHCPBootEntryFilterSetTest(TestCase):
    s1: DHCPScope
    s2: DHCPScope

    queryset: RestrictedQuerySet[DHCPBootEntry, DHCPBootEntry] = DHCPBootEntry.objects.all()

    @classmethod
    def setUpTestData(cls) -> None:
        d = create_test_device("dhcp1")
        cls.s1 = DHCPScope.objects.create(device=d, name="A", range_start="192.168.5.10", range_end="192.168.5.250")
        cls.s2 = DHCPScope.objects.create(device=d, name="B", range_start="192.168.6.10", range_end="192.168.6.250")
        DHCPBootEntry.objects.create(scope=cls.s1, client_arch=0, boot_file="netboot.xyz.kpxe")
        DHCPBootEntry.objects.create(scope=cls.s1, client_arch=7, boot_file="grubx64.efi")
        DHCPBootEntry.objects.create(scope=cls.s2, client_arch=0, boot_file="pxelinux.0")

    def test_scope_id(self) -> None:
        self.assertEqual(DHCPBootEntryFilterSet({"scope_id": [self.s1.pk]}, self.queryset).qs.count(), 2)

    def test_search(self) -> None:
        self.assertEqual(DHCPBootEntryFilterSet({"q": "grubx64"}, self.queryset).qs.count(), 1)


class DHCPv6SubnetFilterSetTest(TestCase):
    d1: Device
    d2: Device

    queryset: RestrictedQuerySet[DHCPv6Subnet, DHCPv6Subnet] = DHCPv6Subnet.objects.all()

    @classmethod
    def setUpTestData(cls) -> None:
        cls.d1 = create_test_device("dhcp1")
        cls.d2 = create_test_device("dhcp2")
        DHCPv6Subnet.objects.create(device=cls.d1, name="HOME6", interface_name="HOME_HOSTS")
        DHCPv6Subnet.objects.create(device=cls.d1, name="IOT6", interface_name="IOT")
        DHCPv6Subnet.objects.create(device=cls.d2, name="LAB6")

    def test_device_id(self) -> None:
        self.assertEqual(DHCPv6SubnetFilterSet({"device_id": [self.d1.pk]}, self.queryset).qs.count(), 2)

    def test_search(self) -> None:
        self.assertEqual(DHCPv6SubnetFilterSet({"q": "HOME_HOSTS"}, self.queryset).qs.count(), 1)


class DHCPv6ReservationFilterSetTest(TestCase):
    s1: DHCPv6Subnet
    s2: DHCPv6Subnet

    queryset: RestrictedQuerySet[DHCPv6Reservation, DHCPv6Reservation] = DHCPv6Reservation.objects.all()

    @classmethod
    def setUpTestData(cls) -> None:
        d = create_test_device("dhcp1")
        cls.s1 = DHCPv6Subnet.objects.create(device=d, name="A6")
        cls.s2 = DHCPv6Subnet.objects.create(device=d, name="B6")
        DHCPv6Reservation.objects.create(subnet=cls.s1, duid="00:01:aa", ip_address="fd00:92:d::11", hostname="nas")
        DHCPv6Reservation.objects.create(subnet=cls.s1, duid="00:01:bb", ip_address="fd00:92:d::12")
        DHCPv6Reservation.objects.create(subnet=cls.s2, duid="00:01:cc", ip_address="fd00:92:e::11")

    def test_subnet_id(self) -> None:
        self.assertEqual(DHCPv6ReservationFilterSet({"subnet_id": [self.s1.pk]}, self.queryset).qs.count(), 2)

    def test_search(self) -> None:
        self.assertEqual(DHCPv6ReservationFilterSet({"q": "nas"}, self.queryset).qs.count(), 1)


class DHCPv6PDPoolFilterSetTest(TestCase):
    s1: DHCPv6Subnet
    s2: DHCPv6Subnet

    queryset: RestrictedQuerySet[DHCPv6PDPool, DHCPv6PDPool] = DHCPv6PDPool.objects.all()

    @classmethod
    def setUpTestData(cls) -> None:
        d = create_test_device("dhcp1")
        cls.s1 = DHCPv6Subnet.objects.create(device=d, name="A6")
        cls.s2 = DHCPv6Subnet.objects.create(device=d, name="B6")
        DHCPv6PDPool.objects.create(subnet=cls.s1, prefix="fd00:92:d::/56", prefix_len=56, delegated_len=64)
        DHCPv6PDPool.objects.create(subnet=cls.s1, prefix="fd00:92:e::/56", prefix_len=56, delegated_len=64)
        DHCPv6PDPool.objects.create(subnet=cls.s2, prefix="fd00:92:f::/56", prefix_len=56, delegated_len=60)

    def test_subnet_id(self) -> None:
        self.assertEqual(DHCPv6PDPoolFilterSet({"subnet_id": [self.s1.pk]}, self.queryset).qs.count(), 2)

    def test_search(self) -> None:
        self.assertEqual(DHCPv6PDPoolFilterSet({"q": "fd00:92:f"}, self.queryset).qs.count(), 1)


class DHCPv6PeerFilterSetTest(TestCase):
    d1: Device
    d2: Device

    queryset: RestrictedQuerySet[DHCPv6Peer, DHCPv6Peer] = DHCPv6Peer.objects.all()

    @classmethod
    def setUpTestData(cls) -> None:
        cls.d1 = create_test_device("dhcp1")
        cls.d2 = create_test_device("dhcp2")
        DHCPv6Peer.objects.create(device=cls.d1, name="ha1", url="https://[fd00::1]:8000/", role="primary")
        DHCPv6Peer.objects.create(device=cls.d1, name="ha2", url="https://[fd00::2]:8000/", role="secondary")
        DHCPv6Peer.objects.create(device=cls.d2, name="ha3", url="https://[fd00::3]:8000/", role="backup")

    def test_device_id(self) -> None:
        self.assertEqual(DHCPv6PeerFilterSet({"device_id": [self.d1.pk]}, self.queryset).qs.count(), 2)

    def test_role(self) -> None:
        self.assertEqual(DHCPv6PeerFilterSet({"role": ["secondary"]}, self.queryset).qs.count(), 1)

    def test_search(self) -> None:
        self.assertEqual(DHCPv6PeerFilterSet({"q": "ha3"}, self.queryset).qs.count(), 1)
