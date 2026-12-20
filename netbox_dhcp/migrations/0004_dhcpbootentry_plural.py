# SPDX-License-Identifier: AGPL-3.0-or-later
from __future__ import annotations

from typing import TYPE_CHECKING

from django.db import migrations

if TYPE_CHECKING:
    from django.db.migrations.operations.base import Operation


class Migration(migrations.Migration):
    dependencies: list[tuple[str, str]] = [("netbox_dhcp", "0003_dhcpbootentry"),]

    operations: list[Operation] = [
        migrations.AlterModelOptions(
            name="dhcpbootentry",
            options={"ordering": ["scope", "client_arch"], "verbose_name": "DHCP Boot Entry", "verbose_name_plural": "DHCP Boot Entries"},
        ),
    ]
