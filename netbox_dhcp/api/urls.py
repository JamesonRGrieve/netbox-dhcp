# SPDX-License-Identifier: AGPL-3.0-or-later
from netbox.api.routers import NetBoxRouter
from . import views

app_name = "netbox_dhcp"

router = NetBoxRouter()
router.register("scopes", views.DHCPScopeViewSet)
router.register("reservations", views.DHCPReservationViewSet)
router.register("options", views.DHCPOptionViewSet)

urlpatterns = router.urls
