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

## Gate and ratchets

Never run lint, type checks or tests on the desktop. The gate runs on a build runner under a Chief of Staff GO, on an
ephemeral NetBox at prod's release with every SI 186 plugin loaded (SOP *Testing a NetBox Plugin on a Build Runner*),
in two tiers; the slow tier runs only once the fast tier is green at that SHA.

- **Fast:** `tools/test_ratchet.py`, `ruff format --check` (zero diff, hard), then the measured metrics: `ruff check`,
  `basedpyright --strict` (app and tests counted apart), `--verifytypes` (needs `netbox_dhcp/py.typed`), `vulture
  --min-confidence 80` and `tools/ratchet.py scan`; then `tools/ratchet.py check fast`.
- **Slow:** `makemigrations netbox_dhcp --check --dry-run`, the suite under coverage (`[tool.coverage]` in
  `pyproject.toml`), then `tools/ratchet.py check slow` and `final`.

`.ratchet-baseline.json` holds every metric; a metric may improve and never regress. The gate never writes the
baseline: a seed or an improvement fails the run with the whole baseline printed between `RATCHET_BASELINE_BEGIN` and
`RATCHET_BASELINE_END`, and that block is committed as the new baseline. `tools/ratchet.py` and `tools/test_ratchet.py`
are byte-identical copies of netbox-host's reference (checked by md5); change them there first.
