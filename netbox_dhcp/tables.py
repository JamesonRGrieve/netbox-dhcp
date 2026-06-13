# SPDX-License-Identifier: AGPL-3.0-or-later
import django_tables2 as tables
from netbox.tables import NetBoxTable, columns
from .models import DHCPOption, DHCPReservation, DHCPScope


class DHCPScopeTable(NetBoxTable):
    device = tables.Column(linkify=True)
    name = tables.Column(linkify=True)
    prefix = tables.Column(linkify=True)
    backend = columns.ChoiceFieldColumn()
    tags = columns.TagColumn(url_name="plugins:netbox_dhcp:dhcpscope_list")

    class Meta(NetBoxTable.Meta):
        model = DHCPScope
        fields = (
            "pk", "id", "device", "name", "interface_name", "prefix", "range_start", "range_end",
            "gateway", "dns_servers", "domain_name", "default_lease_time", "max_lease_time",
            "backend", "enabled", "description", "tags", "created", "last_updated",
        )
        default_columns = ("device", "name", "interface_name", "range_start", "range_end", "enabled")


class DHCPReservationTable(NetBoxTable):
    scope = tables.Column(linkify=True)
    ip_address = tables.Column(linkify=False)
    tags = columns.TagColumn(url_name="plugins:netbox_dhcp:dhcpreservation_list")

    class Meta(NetBoxTable.Meta):
        model = DHCPReservation
        fields = ("pk", "id", "scope", "mac_address", "ip_address", "hostname", "description", "tags", "created", "last_updated")
        default_columns = ("scope", "mac_address", "ip_address", "hostname")


class DHCPOptionTable(NetBoxTable):
    scope = tables.Column(linkify=True)
    tags = columns.TagColumn(url_name="plugins:netbox_dhcp:dhcpoption_list")

    class Meta(NetBoxTable.Meta):
        model = DHCPOption
        fields = ("pk", "id", "scope", "number", "value", "tags", "created", "last_updated")
        default_columns = ("scope", "number", "value")
