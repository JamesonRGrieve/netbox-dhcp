<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->
# netbox-dhcp

A NetBox 4.6 and 4.7 plugin: a **native source of truth for DHCP server scopes, reservations, and options**.
NetBox core models addresses and ranges for *IPAM*, but has no model for **DHCP server config** —
which interface serves which pool, static MAC→IP reservations, lease times, and per-scope options.
This plugin fills that gap so a DHCP server (OPNsense ISC/Kea/dnsmasq, …) can be provisioned from
NetBox intent.

## Model

- **DHCPScope** — a pool served by a device: `device` (the DHCP server), `interface_name`, optional
  `prefix` (the subnet), `range_start`/`range_end`, `gateway`, `dns_servers`, `domain_name`,
  `default_lease_time`/`max_lease_time`, `backend`, `enabled`.
- **DHCPReservation** — a static lease within a scope: `mac_address` → `ip_address`, `hostname`.
- **DHCPOption** — a per-scope DHCP option (`number` → `value`).

All inherit `NetBoxModel` (custom fields, tags, change logging, GraphQL, REST API). A scope's
reservations and options cascade with it; a reservation's IP must be unique within its scope.

## Install

```bash
uv pip install --python /opt/netbox/venv/bin/python -e .
# add "netbox_dhcp" to PLUGINS in configuration.py
python manage.py migrate netbox_dhcp
python manage.py collectstatic --no-input
systemctl restart netbox netbox-rq
```

## Develop / test

```bash
python /opt/netbox/app/netbox/manage.py test netbox_dhcp --keepdb -v2
python /opt/netbox/app/netbox/manage.py makemigrations netbox_dhcp --check --dry-run
```

## License

AGPL-3.0-or-later.
