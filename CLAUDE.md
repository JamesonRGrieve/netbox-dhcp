# netbox-dhcp — Agent Operating Guide

Same engineering + test discipline as `../netbox-pf`, `../netbox-fs`, `../netbox-system-services`.

`netbox-dhcp` is an **AGPL-3.0** NetBox 4.6 plugin: the **native source of truth for DHCP server
scopes, reservations, and options** — the DHCP-server config NetBox core lacks (it models IPAM
addresses/ranges, not which device serves which pool). Depends only on NetBox core (dcim/ipam).

---

## Key Directives / Rules
- Required-for-function parameters are **required positional**.
- Any source change gets **comprehensive tests WITHOUT MOCKS** under `netbox_dhcp/tests/`.
- Concise code; **SPDX header on every source file**.
- Do NOT make assumptions or answer with "probably". Do NOT skip a failing test.
- **Mock nothing** — real test DB only.
- Imports package-relative inside `netbox_dhcp`; models inherit `netbox.models.NetBoxModel`.
- Migrations are **hand-authored**; verify with `makemigrations netbox_dhcp --check --dry-run`.

## Architecture
| File | Responsibility |
|------|----------------|
| `__init__.py` | `PluginConfig` — name `netbox_dhcp`, `base_url='dhcp'` |
| `choices.py` | `DHCPBackendChoices` (isc/kea/dnsmasq/other) |
| `models.py` | `DHCPScope`, `DHCPReservation`, `DHCPOption` |
| `migrations/` | hand-authored schema |
| `api/`, `filtersets.py`, `tables.py`, `forms.py`, `views.py`, `urls.py`, `navigation.py`, `templates/` | REST API + UI |

### Model notes
- `DHCPScope.device` FK → CASCADE; `range_start`/`range_end`/`gateway` are `GenericIPAddressField`.
- `DHCPReservation`/`DHCPOption` FK → DHCPScope CASCADE; unique `(scope, mac_address)` / `(scope, number)`.
- `DHCPScope.clean()` validates `range_start <= range_end` (same IP version).

## Testing (NO MOCKS — real DB)
`python /opt/netbox/app/netbox/manage.py test netbox_dhcp --keepdb -v2`. Cover every model,
serializer, filterset, view, plus the range-order validation and the uniqueness constraints.

## Licensing
**AGPL-3.0-or-later**. SPDX header in every file.
