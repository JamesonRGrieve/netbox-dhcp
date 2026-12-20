# SPDX-License-Identifier: AGPL-3.0-or-later
# Hand-authored initial migration (NetBox disables makemigrations in production). Verify with:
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
    initial: bool = True
    dependencies: list[tuple[str, str]] = [
        ("dcim", "0001_initial"),
        ("ipam", "0001_initial"),
        ("extras", "0001_initial"),
    ]
    operations: list[Operation] = [
        migrations.CreateModel(
            name="DHCPScope",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False)),
                ("created", models.DateTimeField(auto_now_add=True, blank=True, null=True)),
                ("last_updated", models.DateTimeField(auto_now=True, blank=True, null=True)),
                ("custom_field_data", models.JSONField(blank=True, default=dict, encoder=utilities.json.CustomFieldJSONEncoder)),
                ("name", models.CharField(max_length=128)),
                ("interface_name", models.CharField(blank=True, max_length=128)),
                ("range_start", models.GenericIPAddressField()),
                ("range_end", models.GenericIPAddressField()),
                ("gateway", models.GenericIPAddressField(blank=True, null=True)),
                ("dns_servers", models.CharField(blank=True, max_length=255)),
                ("domain_name", models.CharField(blank=True, max_length=255)),
                ("default_lease_time", models.PositiveIntegerField(blank=True, null=True)),
                ("max_lease_time", models.PositiveIntegerField(blank=True, null=True)),
                ("backend", models.CharField(blank=True, max_length=16)),
                ("enabled", models.BooleanField(default=True)),
                ("description", models.CharField(blank=True, max_length=200)),
                ("device", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="dhcp_scopes", to="dcim.device")),
                ("prefix", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name="dhcp_scopes", to="ipam.prefix")),
                ("tags", taggit.managers.TaggableManager(through="extras.TaggedItem", to="extras.Tag")),
            ],
            options={
                "verbose_name": "DHCP Scope",
                "ordering": ["device", "name"],
                "constraints": [models.UniqueConstraint(fields=("device", "name"), name="netbox_dhcp_scope_unique_device_name")],
            },
        ),
        migrations.CreateModel(
            name="DHCPReservation",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False)),
                ("created", models.DateTimeField(auto_now_add=True, blank=True, null=True)),
                ("last_updated", models.DateTimeField(auto_now=True, blank=True, null=True)),
                ("custom_field_data", models.JSONField(blank=True, default=dict, encoder=utilities.json.CustomFieldJSONEncoder)),
                ("mac_address", models.CharField(max_length=17)),
                ("ip_address", models.GenericIPAddressField()),
                ("hostname", models.CharField(blank=True, max_length=128)),
                ("description", models.CharField(blank=True, max_length=200)),
                ("scope", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="reservations", to="netbox_dhcp.dhcpscope")),
                ("tags", taggit.managers.TaggableManager(through="extras.TaggedItem", to="extras.Tag")),
            ],
            options={
                "verbose_name": "DHCP Reservation",
                "ordering": ["scope", "ip_address"],
                "constraints": [models.UniqueConstraint(fields=("scope", "mac_address"), name="netbox_dhcp_reservation_unique_scope_mac")],
            },
        ),
        migrations.CreateModel(
            name="DHCPOption",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False)),
                ("created", models.DateTimeField(auto_now_add=True, blank=True, null=True)),
                ("last_updated", models.DateTimeField(auto_now=True, blank=True, null=True)),
                ("custom_field_data", models.JSONField(blank=True, default=dict, encoder=utilities.json.CustomFieldJSONEncoder)),
                ("number", models.PositiveSmallIntegerField()),
                ("value", models.CharField(max_length=255)),
                ("scope", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="options", to="netbox_dhcp.dhcpscope")),
                ("tags", taggit.managers.TaggableManager(through="extras.TaggedItem", to="extras.Tag")),
            ],
            options={
                "verbose_name": "DHCP Option",
                "ordering": ["scope", "number"],
                "constraints": [models.UniqueConstraint(fields=("scope", "number"), name="netbox_dhcp_option_unique_scope_number")],
            },
        ),
    ]
