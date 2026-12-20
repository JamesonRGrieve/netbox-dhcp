# SPDX-License-Identifier: AGPL-3.0-or-later
"""DHCP server model: a scope (pool) served by a device, its static reservations, and options."""

from __future__ import annotations

from ipaddress import ip_address
from typing import Any, ClassVar

from django.core.exceptions import ValidationError
from django.db import models
from django.urls import reverse
from netbox.models import NetBoxModel

from .choices import DHCPBackendChoices, DHCPv6PeerRoleChoices


class DHCPScope(NetBoxModel):
    """A DHCP pool served by a device on one interface/subnet."""

    device: models.ForeignKey[Any] = models.ForeignKey(
        "dcim.Device",
        on_delete=models.CASCADE,
        related_name="dhcp_scopes",
        help_text="The device serving this scope (the DHCP server).",
    )
    device_id: int
    name: models.CharField[str] = models.CharField(
        max_length=128, help_text="Scope label (often the interface/subnet name)."
    )
    interface_name: models.CharField[str] = models.CharField(
        max_length=128, blank=True, help_text="Server interface token (e.g. OPNsense HOME_HOSTS)."
    )
    prefix: models.ForeignKey[Any | None] = models.ForeignKey(
        "ipam.Prefix",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="dhcp_scopes",
        help_text="The subnet this scope serves.",
    )
    range_start: models.GenericIPAddressField[str] = models.GenericIPAddressField(
        help_text="First address of the pool."
    )
    range_end: models.GenericIPAddressField[str] = models.GenericIPAddressField(help_text="Last address of the pool.")
    gateway: models.GenericIPAddressField[str | None] = models.GenericIPAddressField(
        null=True, blank=True, help_text="Gateway offered to clients."
    )
    dns_servers: models.CharField[str] = models.CharField(
        max_length=255, blank=True, help_text="Comma-separated DNS servers."
    )
    domain_name: models.CharField[str] = models.CharField(max_length=255, blank=True)
    default_lease_time: models.PositiveIntegerField[int | None] = models.PositiveIntegerField(
        null=True, blank=True, help_text="Seconds."
    )
    max_lease_time: models.PositiveIntegerField[int | None] = models.PositiveIntegerField(
        null=True, blank=True, help_text="Seconds."
    )
    backend: models.CharField[str] = models.CharField(max_length=16, choices=DHCPBackendChoices, blank=True)
    enabled: models.BooleanField[bool] = models.BooleanField(default=True)
    description: models.CharField[str] = models.CharField(max_length=200, blank=True)

    class Meta:
        ordering: ClassVar[list[str]] = ["device", "name"]
        verbose_name = "DHCP Scope"
        constraints: ClassVar[tuple[models.UniqueConstraint, ...]] = (
            models.UniqueConstraint(fields=["device", "name"], name="netbox_dhcp_scope_unique_device_name"),
        )

    def __str__(self) -> str:
        return f"{self.device}: {self.name}"

    def get_absolute_url(self) -> str:
        return reverse("plugins:netbox_dhcp:dhcpscope", args=[self.pk])

    def clean(self) -> None:
        super().clean()
        if self.range_start and self.range_end:
            try:
                start, end = ip_address(self.range_start), ip_address(self.range_end)
            except ValueError:
                return
            if start.version != end.version:
                raise ValidationError({"range_end": "Range start and end must be the same IP version."})
            if int(end) < int(start):
                raise ValidationError({"range_end": "range_end must be greater than or equal to range_start."})


class DHCPReservation(NetBoxModel):
    """A static MAC->IP reservation within a scope."""

    scope: models.ForeignKey[DHCPScope] = models.ForeignKey(
        DHCPScope, on_delete=models.CASCADE, related_name="reservations"
    )
    mac_address: models.CharField[str] = models.CharField(max_length=17, help_text="Client MAC (aa:bb:cc:dd:ee:ff).")
    ip_address: models.GenericIPAddressField[str] = models.GenericIPAddressField()
    hostname: models.CharField[str] = models.CharField(max_length=128, blank=True)
    description: models.CharField[str] = models.CharField(max_length=200, blank=True)

    class Meta:
        ordering: ClassVar[list[str]] = ["scope", "ip_address"]
        verbose_name = "DHCP Reservation"
        constraints: ClassVar[tuple[models.UniqueConstraint, ...]] = (
            models.UniqueConstraint(fields=["scope", "mac_address"], name="netbox_dhcp_reservation_unique_scope_mac"),
        )

    def __str__(self) -> str:
        return f"{self.mac_address} -> {self.ip_address}"

    def get_absolute_url(self) -> str:
        return reverse("plugins:netbox_dhcp:dhcpreservation", args=[self.pk])


class DHCPOption(NetBoxModel):
    """A DHCP option set on a scope (option number -> value)."""

    scope: models.ForeignKey[DHCPScope] = models.ForeignKey(DHCPScope, on_delete=models.CASCADE, related_name="options")
    number: models.PositiveSmallIntegerField[int] = models.PositiveSmallIntegerField(
        help_text="DHCP option code (1-254)."
    )
    value: models.CharField[str] = models.CharField(max_length=255)

    class Meta:
        ordering: ClassVar[list[str]] = ["scope", "number"]
        verbose_name = "DHCP Option"
        constraints: ClassVar[tuple[models.UniqueConstraint, ...]] = (
            models.UniqueConstraint(fields=["scope", "number"], name="netbox_dhcp_option_unique_scope_number"),
        )

    def __str__(self) -> str:
        return f"option {self.number}"

    def get_absolute_url(self) -> str:
        return reverse("plugins:netbox_dhcp:dhcpoption", args=[self.pk])


class DHCPBootEntry(NetBoxModel):
    """Arch-matched PXE boot: maps a DHCP option-93 client architecture to a
    boot file + TFTP server within a scope, so one subnet can serve BIOS,
    IA32-UEFI and x64-UEFI clients different loaders."""

    scope: models.ForeignKey[DHCPScope] = models.ForeignKey(
        DHCPScope,
        on_delete=models.CASCADE,
        related_name="boot_entries",
        help_text="The scope this boot entry applies to.",
    )
    client_arch: models.PositiveSmallIntegerField[int] = models.PositiveSmallIntegerField(
        help_text="DHCP option 93 client architecture: 0=BIOS x86, 6=IA32 UEFI, "
        "7=x64 UEFI (BC), 9=x86-64 UEFI, 11=ARM64 UEFI.",
    )
    boot_file: models.CharField[str] = models.CharField(
        max_length=255,
        help_text="NBP filename served to this arch (e.g. netboot.xyz.kpxe, grubia32.efi, grubx64.efi).",
    )
    tftp_server: models.CharField[str] = models.CharField(
        max_length=255,
        blank=True,
        help_text="TFTP server IP/host for this arch (blank = scope default).",
    )
    description: models.CharField[str] = models.CharField(max_length=200, blank=True)

    class Meta:
        ordering: ClassVar[list[str]] = ["scope", "client_arch"]
        verbose_name = "DHCP Boot Entry"
        verbose_name_plural = "DHCP Boot Entries"
        constraints: ClassVar[tuple[models.UniqueConstraint, ...]] = (
            models.UniqueConstraint(fields=["scope", "client_arch"], name="netbox_dhcp_bootentry_unique_scope_arch"),
        )

    def __str__(self) -> str:
        return f"arch {self.client_arch} -> {self.boot_file}"

    def get_absolute_url(self) -> str:
        return reverse("plugins:netbox_dhcp:dhcpbootentry", args=[self.pk])


class DHCPv6Subnet(NetBoxModel):
    """A DHCPv6 subnet served by a device on one interface/prefix (the v6 parent)."""

    device: models.ForeignKey[Any] = models.ForeignKey(
        "dcim.Device",
        on_delete=models.CASCADE,
        related_name="dhcpv6_subnets",
        help_text="The device serving this v6 subnet (the DHCPv6 server).",
    )
    device_id: int
    name: models.CharField[str] = models.CharField(
        max_length=100, help_text="Subnet label (often the interface/prefix name)."
    )
    prefix: models.ForeignKey[Any | None] = models.ForeignKey(
        "ipam.Prefix",
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="+",
        help_text="The IPv6 prefix this subnet serves.",
    )
    interface_name: models.CharField[str] = models.CharField(
        max_length=64, blank=True, help_text="Server interface token (e.g. OPNsense HOME_HOSTS)."
    )
    pools: models.TextField[str] = models.TextField(blank=True, help_text="One start-end range per line.")
    dns_servers: models.CharField[str] = models.CharField(
        max_length=255, blank=True, help_text="Comma-separated DNS servers."
    )
    domain_search: models.CharField[str] = models.CharField(
        max_length=255, blank=True, help_text="Comma-separated domain search list."
    )
    enabled: models.BooleanField[bool] = models.BooleanField(default=True)

    class Meta:
        ordering: ClassVar[list[str]] = ["device", "name"]
        verbose_name = "DHCPv6 Subnet"
        constraints: ClassVar[tuple[models.UniqueConstraint, ...]] = (
            models.UniqueConstraint(fields=["device", "name"], name="netbox_dhcp_v6subnet_unique_device_name"),
        )

    def __str__(self) -> str:
        return f"{self.device}: {self.name}"

    def get_absolute_url(self) -> str:
        return reverse("plugins:netbox_dhcp:dhcpv6subnet", args=[self.pk])


class DHCPv6Reservation(NetBoxModel):
    """A static DUID->IPv6 reservation within a v6 subnet."""

    subnet: models.ForeignKey[DHCPv6Subnet] = models.ForeignKey(
        DHCPv6Subnet, on_delete=models.CASCADE, related_name="reservations"
    )
    duid: models.CharField[str] = models.CharField(max_length=130, help_text="Client DUID.")
    ip_address: models.GenericIPAddressField[str] = models.GenericIPAddressField(protocol="IPv6")
    hostname: models.CharField[str] = models.CharField(max_length=255, blank=True)
    description: models.CharField[str] = models.CharField(max_length=200, blank=True)

    class Meta:
        ordering: ClassVar[list[str]] = ["subnet", "duid"]
        verbose_name = "DHCPv6 Reservation"
        constraints: ClassVar[tuple[models.UniqueConstraint, ...]] = (
            models.UniqueConstraint(fields=["subnet", "duid"], name="netbox_dhcp_v6reservation_unique_subnet_duid"),
        )

    def __str__(self) -> str:
        return f"{self.duid} -> {self.ip_address}"

    def get_absolute_url(self) -> str:
        return reverse("plugins:netbox_dhcp:dhcpv6reservation", args=[self.pk])


class DHCPv6PDPool(NetBoxModel):
    """A prefix-delegation pool within a v6 subnet."""

    subnet: models.ForeignKey[DHCPv6Subnet] = models.ForeignKey(
        DHCPv6Subnet, on_delete=models.CASCADE, related_name="pd_pools"
    )
    prefix: models.CharField[str] = models.CharField(
        max_length=64, help_text="Delegation pool prefix, e.g. fd00:92:d::/56."
    )
    prefix_len: models.PositiveSmallIntegerField[int] = models.PositiveSmallIntegerField(
        help_text="Length of the delegation pool prefix."
    )
    delegated_len: models.PositiveSmallIntegerField[int] = models.PositiveSmallIntegerField(
        help_text="Length of each delegated prefix."
    )
    description: models.CharField[str] = models.CharField(max_length=200, blank=True)

    class Meta:
        ordering: ClassVar[list[str]] = ["subnet", "prefix"]
        verbose_name = "DHCPv6 PD Pool"

    def __str__(self) -> str:
        return f"{self.prefix} ({self.delegated_len})"

    def get_absolute_url(self) -> str:
        return reverse("plugins:netbox_dhcp:dhcpv6pdpool", args=[self.pk])


class DHCPv6Peer(NetBoxModel):
    """A DHCPv6 HA control-plane peer for a device."""

    device: models.ForeignKey[Any] = models.ForeignKey(
        "dcim.Device",
        on_delete=models.CASCADE,
        related_name="dhcpv6_peers",
        help_text="The device this control-plane peer belongs to.",
    )
    device_id: int
    name: models.CharField[str] = models.CharField(max_length=100)
    url: models.CharField[str] = models.CharField(max_length=255, help_text="Control-channel URL of the peer.")
    role: models.CharField[str] = models.CharField(
        max_length=16, choices=DHCPv6PeerRoleChoices, default=DHCPv6PeerRoleChoices.PRIMARY
    )

    class Meta:
        ordering: ClassVar[list[str]] = ["device", "name"]
        verbose_name = "DHCPv6 Peer"
        constraints: ClassVar[tuple[models.UniqueConstraint, ...]] = (
            models.UniqueConstraint(fields=["device", "name"], name="netbox_dhcp_v6peer_unique_device_name"),
        )

    def __str__(self) -> str:
        return f"{self.device}: {self.name}"

    def get_absolute_url(self) -> str:
        return reverse("plugins:netbox_dhcp:dhcpv6peer", args=[self.pk])
