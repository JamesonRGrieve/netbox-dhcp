# SPDX-License-Identifier: AGPL-3.0-or-later
"""How a DHCPv6 subnet page shows its pools."""

from __future__ import annotations

from importlib import import_module
from typing import Any

_test: Any = import_module("django.test")
_TestCase: Any = _test.TestCase


def _viewer() -> Any:
    users: Any = import_module("users.models")
    return users.User.objects.create_superuser("page-viewer", "viewer@example.com", "pass")


class SubnetPoolsTest(_TestCase):
    def test_pools(self) -> None:
        self.client.force_login(_viewer())
        testing: Any = import_module("utilities.testing")
        models: Any = import_module("netbox_dhcp.models")
        device = testing.create_test_device("pools1")
        row = '<th scope="row">Pools</th><td>'
        for name, pools, shown in (
            ("set", "2001:db8::10-2001:db8::20", '<pre class="mb-0">2001:db8::10-2001:db8::20</pre>'),
            ("unset", "", '<span class="text-muted">'),
        ):
            with self.subTest(pools=name):
                subnet = models.DHCPv6Subnet.objects.create(device=device, name=name, pools=pools)
                self.assertContains(self.client.get(subnet.get_absolute_url()), row + shown)
