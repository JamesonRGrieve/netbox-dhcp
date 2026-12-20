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
        ("netbox_dhcp", "0002_dhcpv6"),
        ("extras", "0001_initial"),
    ]
    operations: list[Operation] = [
        migrations.CreateModel(
            name="DHCPBootEntry",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False)),
                ("created", models.DateTimeField(auto_now_add=True, blank=True, null=True)),
                ("last_updated", models.DateTimeField(auto_now=True, blank=True, null=True)),
                ("custom_field_data", models.JSONField(blank=True, default=dict, encoder=utilities.json.CustomFieldJSONEncoder)),
                ("client_arch", models.PositiveSmallIntegerField()),
                ("boot_file", models.CharField(max_length=255)),
                ("tftp_server", models.CharField(blank=True, max_length=255)),
                ("description", models.CharField(blank=True, max_length=200)),
                ("scope", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="boot_entries", to="netbox_dhcp.dhcpscope")),
                ("tags", taggit.managers.TaggableManager(through="extras.TaggedItem", to="extras.Tag")),
            ],
            options={
                "verbose_name": "DHCP Boot Entry",
                "ordering": ["scope", "client_arch"],
                "constraints": [models.UniqueConstraint(fields=("scope", "client_arch"), name="netbox_dhcp_bootentry_unique_scope_arch")],
            },
        ),
    ]
