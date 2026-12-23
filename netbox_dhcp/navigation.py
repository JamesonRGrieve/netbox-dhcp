# SPDX-License-Identifier: AGPL-3.0-or-later
from __future__ import annotations

from netbox.plugins import PluginMenu, PluginMenuButton, PluginMenuItem

from .menuperms import guarded

_scopes = PluginMenuItem(
    link="plugins:netbox_dhcp:dhcpscope_list",
    link_text="Scopes",
    buttons=[PluginMenuButton("plugins:netbox_dhcp:dhcpscope_add", "Add", "mdi mdi-plus-thick")],
)
_reservations = PluginMenuItem(
    link="plugins:netbox_dhcp:dhcpreservation_list",
    link_text="Reservations",
    buttons=[PluginMenuButton("plugins:netbox_dhcp:dhcpreservation_add", "Add", "mdi mdi-plus-thick")],
)
_options = PluginMenuItem(
    link="plugins:netbox_dhcp:dhcpoption_list",
    link_text="Options",
    buttons=[PluginMenuButton("plugins:netbox_dhcp:dhcpoption_add", "Add", "mdi mdi-plus-thick")],
)
_boot_entries = PluginMenuItem(
    link="plugins:netbox_dhcp:dhcpbootentry_list",
    link_text="Boot Entries",
    buttons=[PluginMenuButton("plugins:netbox_dhcp:dhcpbootentry_add", "Add", "mdi mdi-plus-thick")],
)
_v6_subnets = PluginMenuItem(
    link="plugins:netbox_dhcp:dhcpv6subnet_list",
    link_text="Subnets",
    buttons=[PluginMenuButton("plugins:netbox_dhcp:dhcpv6subnet_add", "Add", "mdi mdi-plus-thick")],
)
_v6_reservations = PluginMenuItem(
    link="plugins:netbox_dhcp:dhcpv6reservation_list",
    link_text="Reservations",
    buttons=[PluginMenuButton("plugins:netbox_dhcp:dhcpv6reservation_add", "Add", "mdi mdi-plus-thick")],
)
_v6_pd_pools = PluginMenuItem(
    link="plugins:netbox_dhcp:dhcpv6pdpool_list",
    link_text="PD Pools",
    buttons=[PluginMenuButton("plugins:netbox_dhcp:dhcpv6pdpool_add", "Add", "mdi mdi-plus-thick")],
)
_v6_peers = PluginMenuItem(
    link="plugins:netbox_dhcp:dhcpv6peer_list",
    link_text="Peers",
    buttons=[PluginMenuButton("plugins:netbox_dhcp:dhcpv6peer_add", "Add", "mdi mdi-plus-thick")],
)

menu: PluginMenu = PluginMenu(
    label="DHCP",
    groups=(
        ("DHCP", (_scopes, _reservations, _options, _boot_entries)),
        ("DHCPv6", (_v6_subnets, _v6_reservations, _v6_pd_pools, _v6_peers)),
    ),
    icon_class="mdi mdi-ip-network-outline",
)
menu = guarded(menu)
