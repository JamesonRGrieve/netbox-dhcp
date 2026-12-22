# SPDX-License-Identifier: AGPL-3.0-or-later
"""netbox-dhcp: a native NetBox source of truth for DHCP server scopes, reservations, and options.

NetBox core models IPAM addresses and ranges but not DHCP *server* configuration — which device
serves which pool, static MAC->IP reservations, lease times, per-scope options. This plugin models
that intent so a DHCP server (OPNsense ISC/Kea/dnsmasq, …) can be provisioned from NetBox.
"""

from netbox.plugins import PluginConfig

__version__ = "0.0.1"


class NetBoxDHCPConfig(PluginConfig):
    name = "netbox_dhcp"
    verbose_name: str = "DHCP"
    description = "Native SoT for DHCP scopes, reservations, and options"
    version = __version__
    author = "Jameson"
    base_url = "dhcp"
    min_version = "4.6.0"
    max_version = "4.7.99"


config = NetBoxDHCPConfig
