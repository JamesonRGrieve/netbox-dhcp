# SPDX-License-Identifier: AGPL-3.0-or-later
from __future__ import annotations

from django.urls import URLPattern, path
from netbox.views.generic import ObjectChangeLogView, ObjectJournalView

from . import models, views
from .bulk import bulk_for_lists

urlpatterns: list[URLPattern] = [
    # Scopes
    path("scopes/", views.DHCPScopeListView.as_view(), name="dhcpscope_list"),
    path("scopes/add/", views.DHCPScopeEditView.as_view(), name="dhcpscope_add"),
    path("scopes/delete/", views.DHCPScopeBulkDeleteView.as_view(), name="dhcpscope_bulk_delete"),
    path("scopes/<int:pk>/", views.DHCPScopeView.as_view(), name="dhcpscope"),
    path("scopes/<int:pk>/edit/", views.DHCPScopeEditView.as_view(), name="dhcpscope_edit"),
    path("scopes/<int:pk>/delete/", views.DHCPScopeDeleteView.as_view(), name="dhcpscope_delete"),
    path(
        "scopes/<int:pk>/changelog/",
        ObjectChangeLogView.as_view(),
        name="dhcpscope_changelog",
        kwargs={"model": models.DHCPScope},
    ),
    path(
        "scopes/<int:pk>/journal/",
        ObjectJournalView.as_view(),
        name="dhcpscope_journal",
        kwargs={"model": models.DHCPScope},
    ),
    # Reservations
    path("reservations/", views.DHCPReservationListView.as_view(), name="dhcpreservation_list"),
    path("reservations/add/", views.DHCPReservationEditView.as_view(), name="dhcpreservation_add"),
    path("reservations/delete/", views.DHCPReservationBulkDeleteView.as_view(), name="dhcpreservation_bulk_delete"),
    path("reservations/<int:pk>/", views.DHCPReservationView.as_view(), name="dhcpreservation"),
    path("reservations/<int:pk>/edit/", views.DHCPReservationEditView.as_view(), name="dhcpreservation_edit"),
    path("reservations/<int:pk>/delete/", views.DHCPReservationDeleteView.as_view(), name="dhcpreservation_delete"),
    path(
        "reservations/<int:pk>/changelog/",
        ObjectChangeLogView.as_view(),
        name="dhcpreservation_changelog",
        kwargs={"model": models.DHCPReservation},
    ),
    path(
        "reservations/<int:pk>/journal/",
        ObjectJournalView.as_view(),
        name="dhcpreservation_journal",
        kwargs={"model": models.DHCPReservation},
    ),
    # Options
    path("options/", views.DHCPOptionListView.as_view(), name="dhcpoption_list"),
    path("options/add/", views.DHCPOptionEditView.as_view(), name="dhcpoption_add"),
    path("options/delete/", views.DHCPOptionBulkDeleteView.as_view(), name="dhcpoption_bulk_delete"),
    path("options/<int:pk>/", views.DHCPOptionView.as_view(), name="dhcpoption"),
    path("options/<int:pk>/edit/", views.DHCPOptionEditView.as_view(), name="dhcpoption_edit"),
    path("options/<int:pk>/delete/", views.DHCPOptionDeleteView.as_view(), name="dhcpoption_delete"),
    path(
        "options/<int:pk>/changelog/",
        ObjectChangeLogView.as_view(),
        name="dhcpoption_changelog",
        kwargs={"model": models.DHCPOption},
    ),
    path(
        "options/<int:pk>/journal/",
        ObjectJournalView.as_view(),
        name="dhcpoption_journal",
        kwargs={"model": models.DHCPOption},
    ),
    # Boot Entries
    path("boot-entries/", views.DHCPBootEntryListView.as_view(), name="dhcpbootentry_list"),
    path("boot-entries/add/", views.DHCPBootEntryEditView.as_view(), name="dhcpbootentry_add"),
    path("boot-entries/delete/", views.DHCPBootEntryBulkDeleteView.as_view(), name="dhcpbootentry_bulk_delete"),
    path("boot-entries/<int:pk>/", views.DHCPBootEntryView.as_view(), name="dhcpbootentry"),
    path("boot-entries/<int:pk>/edit/", views.DHCPBootEntryEditView.as_view(), name="dhcpbootentry_edit"),
    path("boot-entries/<int:pk>/delete/", views.DHCPBootEntryDeleteView.as_view(), name="dhcpbootentry_delete"),
    path(
        "boot-entries/<int:pk>/changelog/",
        ObjectChangeLogView.as_view(),
        name="dhcpbootentry_changelog",
        kwargs={"model": models.DHCPBootEntry},
    ),
    path(
        "boot-entries/<int:pk>/journal/",
        ObjectJournalView.as_view(),
        name="dhcpbootentry_journal",
        kwargs={"model": models.DHCPBootEntry},
    ),
    # DHCPv6 Subnets
    path("dhcpv6-subnets/", views.DHCPv6SubnetListView.as_view(), name="dhcpv6subnet_list"),
    path("dhcpv6-subnets/add/", views.DHCPv6SubnetEditView.as_view(), name="dhcpv6subnet_add"),
    path("dhcpv6-subnets/delete/", views.DHCPv6SubnetBulkDeleteView.as_view(), name="dhcpv6subnet_bulk_delete"),
    path("dhcpv6-subnets/<int:pk>/", views.DHCPv6SubnetView.as_view(), name="dhcpv6subnet"),
    path("dhcpv6-subnets/<int:pk>/edit/", views.DHCPv6SubnetEditView.as_view(), name="dhcpv6subnet_edit"),
    path("dhcpv6-subnets/<int:pk>/delete/", views.DHCPv6SubnetDeleteView.as_view(), name="dhcpv6subnet_delete"),
    path(
        "dhcpv6-subnets/<int:pk>/changelog/",
        ObjectChangeLogView.as_view(),
        name="dhcpv6subnet_changelog",
        kwargs={"model": models.DHCPv6Subnet},
    ),
    path(
        "dhcpv6-subnets/<int:pk>/journal/",
        ObjectJournalView.as_view(),
        name="dhcpv6subnet_journal",
        kwargs={"model": models.DHCPv6Subnet},
    ),
    # DHCPv6 Reservations
    path("dhcpv6-reservations/", views.DHCPv6ReservationListView.as_view(), name="dhcpv6reservation_list"),
    path("dhcpv6-reservations/add/", views.DHCPv6ReservationEditView.as_view(), name="dhcpv6reservation_add"),
    path(
        "dhcpv6-reservations/delete/",
        views.DHCPv6ReservationBulkDeleteView.as_view(),
        name="dhcpv6reservation_bulk_delete",
    ),
    path("dhcpv6-reservations/<int:pk>/", views.DHCPv6ReservationView.as_view(), name="dhcpv6reservation"),
    path(
        "dhcpv6-reservations/<int:pk>/edit/", views.DHCPv6ReservationEditView.as_view(), name="dhcpv6reservation_edit"
    ),
    path(
        "dhcpv6-reservations/<int:pk>/delete/",
        views.DHCPv6ReservationDeleteView.as_view(),
        name="dhcpv6reservation_delete",
    ),
    path(
        "dhcpv6-reservations/<int:pk>/changelog/",
        ObjectChangeLogView.as_view(),
        name="dhcpv6reservation_changelog",
        kwargs={"model": models.DHCPv6Reservation},
    ),
    path(
        "dhcpv6-reservations/<int:pk>/journal/",
        ObjectJournalView.as_view(),
        name="dhcpv6reservation_journal",
        kwargs={"model": models.DHCPv6Reservation},
    ),
    # DHCPv6 PD Pools
    path("dhcpv6-pd-pools/", views.DHCPv6PDPoolListView.as_view(), name="dhcpv6pdpool_list"),
    path("dhcpv6-pd-pools/add/", views.DHCPv6PDPoolEditView.as_view(), name="dhcpv6pdpool_add"),
    path("dhcpv6-pd-pools/delete/", views.DHCPv6PDPoolBulkDeleteView.as_view(), name="dhcpv6pdpool_bulk_delete"),
    path("dhcpv6-pd-pools/<int:pk>/", views.DHCPv6PDPoolView.as_view(), name="dhcpv6pdpool"),
    path("dhcpv6-pd-pools/<int:pk>/edit/", views.DHCPv6PDPoolEditView.as_view(), name="dhcpv6pdpool_edit"),
    path("dhcpv6-pd-pools/<int:pk>/delete/", views.DHCPv6PDPoolDeleteView.as_view(), name="dhcpv6pdpool_delete"),
    path(
        "dhcpv6-pd-pools/<int:pk>/changelog/",
        ObjectChangeLogView.as_view(),
        name="dhcpv6pdpool_changelog",
        kwargs={"model": models.DHCPv6PDPool},
    ),
    path(
        "dhcpv6-pd-pools/<int:pk>/journal/",
        ObjectJournalView.as_view(),
        name="dhcpv6pdpool_journal",
        kwargs={"model": models.DHCPv6PDPool},
    ),
    # DHCPv6 Peers
    path("dhcpv6-peers/", views.DHCPv6PeerListView.as_view(), name="dhcpv6peer_list"),
    path("dhcpv6-peers/add/", views.DHCPv6PeerEditView.as_view(), name="dhcpv6peer_add"),
    path("dhcpv6-peers/delete/", views.DHCPv6PeerBulkDeleteView.as_view(), name="dhcpv6peer_bulk_delete"),
    path("dhcpv6-peers/<int:pk>/", views.DHCPv6PeerView.as_view(), name="dhcpv6peer"),
    path("dhcpv6-peers/<int:pk>/edit/", views.DHCPv6PeerEditView.as_view(), name="dhcpv6peer_edit"),
    path("dhcpv6-peers/<int:pk>/delete/", views.DHCPv6PeerDeleteView.as_view(), name="dhcpv6peer_delete"),
    path(
        "dhcpv6-peers/<int:pk>/changelog/",
        ObjectChangeLogView.as_view(),
        name="dhcpv6peer_changelog",
        kwargs={"model": models.DHCPv6Peer},
    ),
    path(
        "dhcpv6-peers/<int:pk>/journal/",
        ObjectJournalView.as_view(),
        name="dhcpv6peer_journal",
        kwargs={"model": models.DHCPv6Peer},
    ),
]
urlpatterns += bulk_for_lists(urlpatterns)
