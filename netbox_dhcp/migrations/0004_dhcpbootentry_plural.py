# SPDX-License-Identifier: AGPL-3.0-or-later
from django.db import migrations


class Migration(migrations.Migration):
    dependencies = (("netbox_dhcp", "0003_dhcpbootentry"),)

    operations = (
        migrations.AlterModelOptions(
            name="dhcpbootentry",
            options={"ordering": ["scope", "client_arch"], "verbose_name": "DHCP Boot Entry", "verbose_name_plural": "DHCP Boot Entries"},
        ),
    )
