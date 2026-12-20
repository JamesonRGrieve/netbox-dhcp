# SPDX-License-Identifier: AGPL-3.0-or-later
from __future__ import annotations

from netbox.api.routers import NetBoxRouter

from . import views

app_name = "netbox_dhcp"

router: NetBoxRouter = NetBoxRouter()
router.register("scopes", views.DHCPScopeViewSet)
router.register("reservations", views.DHCPReservationViewSet)
router.register("options", views.DHCPOptionViewSet)
router.register("boot-entries", views.DHCPBootEntryViewSet)
router.register("dhcpv6-subnets", views.DHCPv6SubnetViewSet)
router.register("dhcpv6-reservations", views.DHCPv6ReservationViewSet)
router.register("dhcpv6-pd-pools", views.DHCPv6PDPoolViewSet)
router.register("dhcpv6-peers", views.DHCPv6PeerViewSet)

urlpatterns = router.urls
