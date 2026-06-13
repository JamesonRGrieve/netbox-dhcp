# SPDX-License-Identifier: AGPL-3.0-or-later
from netbox.plugins import PluginMenu, PluginMenuButton, PluginMenuItem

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

menu = PluginMenu(
    label="DHCP",
    groups=(("DHCP", (_scopes, _reservations, _options)),),
    icon_class="mdi mdi-ip-network-outline",
)
