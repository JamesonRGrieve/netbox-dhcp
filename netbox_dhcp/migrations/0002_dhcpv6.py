# SPDX-License-Identifier: AGPL-3.0-or-later
# Hand-authored migration (NetBox disables makemigrations in production). Verify with:
#   python manage.py makemigrations netbox_dhcp --check --dry-run   (on a dev/ephemeral NetBox)
from __future__ import annotations

from typing import TYPE_CHECKING

import django.db.models.deletion
import taggit.managers
import utilities.json
from django.db import migrations, models

if TYPE_CHECKING:
    from django.db.migrations.operations.base import Operation


class Migration(migrations.Migration):
    dependencies: list[tuple[str, str]] = [
        ("netbox_dhcp", "0001_initial"),
        ("dcim", "0001_initial"),
        ("ipam", "0001_initial"),
        ("extras", "0001_initial"),
    ]
    operations: list[Operation] = [
        migrations.CreateModel(
            name="DHCPv6Subnet",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False)),
                ("created", models.DateTimeField(auto_now_add=True, blank=True, null=True)),
                ("last_updated", models.DateTimeField(auto_now=True, blank=True, null=True)),
                ("custom_field_data", models.JSONField(blank=True, default=dict, encoder=utilities.json.CustomFieldJSONEncoder)),
                ("name", models.CharField(max_length=100)),
                ("interface_name", models.CharField(blank=True, max_length=64)),
                ("pools", models.TextField(blank=True)),
                ("dns_servers", models.CharField(blank=True, max_length=255)),
                ("domain_search", models.CharField(blank=True, max_length=255)),
                ("enabled", models.BooleanField(default=True)),
                ("device", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="dhcpv6_subnets", to="dcim.device")),
                ("prefix", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.PROTECT, related_name="+", to="ipam.prefix")),
                ("tags", taggit.managers.TaggableManager(through="extras.TaggedItem", to="extras.Tag")),
            ],
            options={
                "verbose_name": "DHCPv6 Subnet",
                "ordering": ["device", "name"],
                "constraints": [models.UniqueConstraint(fields=("device", "name"), name="netbox_dhcp_v6subnet_unique_device_name")],
            },
        ),
        migrations.CreateModel(
            name="DHCPv6Reservation",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False)),
                ("created", models.DateTimeField(auto_now_add=True, blank=True, null=True)),
                ("last_updated", models.DateTimeField(auto_now=True, blank=True, null=True)),
                ("custom_field_data", models.JSONField(blank=True, default=dict, encoder=utilities.json.CustomFieldJSONEncoder)),
                ("duid", models.CharField(max_length=130)),
                ("ip_address", models.GenericIPAddressField(protocol="IPv6")),
                ("hostname", models.CharField(blank=True, max_length=255)),
                ("description", models.CharField(blank=True, max_length=200)),
                ("subnet", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="reservations", to="netbox_dhcp.dhcpv6subnet")),
                ("tags", taggit.managers.TaggableManager(through="extras.TaggedItem", to="extras.Tag")),
            ],
            options={
                "verbose_name": "DHCPv6 Reservation",
                "ordering": ["subnet", "duid"],
                "constraints": [models.UniqueConstraint(fields=("subnet", "duid"), name="netbox_dhcp_v6reservation_unique_subnet_duid")],
            },
        ),
        migrations.CreateModel(
            name="DHCPv6PDPool",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False)),
                ("created", models.DateTimeField(auto_now_add=True, blank=True, null=True)),
                ("last_updated", models.DateTimeField(auto_now=True, blank=True, null=True)),
                ("custom_field_data", models.JSONField(blank=True, default=dict, encoder=utilities.json.CustomFieldJSONEncoder)),
                ("prefix", models.CharField(max_length=64)),
                ("prefix_len", models.PositiveSmallIntegerField()),
                ("delegated_len", models.PositiveSmallIntegerField()),
                ("description", models.CharField(blank=True, max_length=200)),
                ("subnet", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="pd_pools", to="netbox_dhcp.dhcpv6subnet")),
                ("tags", taggit.managers.TaggableManager(through="extras.TaggedItem", to="extras.Tag")),
            ],
            options={
                "verbose_name": "DHCPv6 PD Pool",
                "ordering": ["subnet", "prefix"],
            },
        ),
        migrations.CreateModel(
            name="DHCPv6Peer",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False)),
                ("created", models.DateTimeField(auto_now_add=True, blank=True, null=True)),
                ("last_updated", models.DateTimeField(auto_now=True, blank=True, null=True)),
                ("custom_field_data", models.JSONField(blank=True, default=dict, encoder=utilities.json.CustomFieldJSONEncoder)),
                ("name", models.CharField(max_length=100)),
                ("url", models.CharField(max_length=255)),
                ("role", models.CharField(default="primary", max_length=16)),
                ("device", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="dhcpv6_peers", to="dcim.device")),
                ("tags", taggit.managers.TaggableManager(through="extras.TaggedItem", to="extras.Tag")),
            ],
            options={
                "verbose_name": "DHCPv6 Peer",
                "ordering": ["device", "name"],
                "constraints": [models.UniqueConstraint(fields=("device", "name"), name="netbox_dhcp_v6peer_unique_device_name")],
            },
        ),
    ]
