# SPDX-License-Identifier: AGPL-3.0-or-later
from django.urls import path
from netbox.views.generic import ObjectChangeLogView, ObjectJournalView
from . import models, views

urlpatterns = [
    # Scopes
    path("scopes/", views.DHCPScopeListView.as_view(), name="dhcpscope_list"),
    path("scopes/add/", views.DHCPScopeEditView.as_view(), name="dhcpscope_add"),
    path("scopes/delete/", views.DHCPScopeBulkDeleteView.as_view(), name="dhcpscope_bulk_delete"),
    path("scopes/<int:pk>/", views.DHCPScopeView.as_view(), name="dhcpscope"),
    path("scopes/<int:pk>/edit/", views.DHCPScopeEditView.as_view(), name="dhcpscope_edit"),
    path("scopes/<int:pk>/delete/", views.DHCPScopeDeleteView.as_view(), name="dhcpscope_delete"),
    path("scopes/<int:pk>/changelog/", ObjectChangeLogView.as_view(), name="dhcpscope_changelog", kwargs={"model": models.DHCPScope}),
    path("scopes/<int:pk>/journal/", ObjectJournalView.as_view(), name="dhcpscope_journal", kwargs={"model": models.DHCPScope}),
    # Reservations
    path("reservations/", views.DHCPReservationListView.as_view(), name="dhcpreservation_list"),
    path("reservations/add/", views.DHCPReservationEditView.as_view(), name="dhcpreservation_add"),
    path("reservations/delete/", views.DHCPReservationBulkDeleteView.as_view(), name="dhcpreservation_bulk_delete"),
    path("reservations/<int:pk>/", views.DHCPReservationView.as_view(), name="dhcpreservation"),
    path("reservations/<int:pk>/edit/", views.DHCPReservationEditView.as_view(), name="dhcpreservation_edit"),
    path("reservations/<int:pk>/delete/", views.DHCPReservationDeleteView.as_view(), name="dhcpreservation_delete"),
    path("reservations/<int:pk>/changelog/", ObjectChangeLogView.as_view(), name="dhcpreservation_changelog", kwargs={"model": models.DHCPReservation}),
    path("reservations/<int:pk>/journal/", ObjectJournalView.as_view(), name="dhcpreservation_journal", kwargs={"model": models.DHCPReservation}),
    # Options
    path("options/", views.DHCPOptionListView.as_view(), name="dhcpoption_list"),
    path("options/add/", views.DHCPOptionEditView.as_view(), name="dhcpoption_add"),
    path("options/delete/", views.DHCPOptionBulkDeleteView.as_view(), name="dhcpoption_bulk_delete"),
    path("options/<int:pk>/", views.DHCPOptionView.as_view(), name="dhcpoption"),
    path("options/<int:pk>/edit/", views.DHCPOptionEditView.as_view(), name="dhcpoption_edit"),
    path("options/<int:pk>/delete/", views.DHCPOptionDeleteView.as_view(), name="dhcpoption_delete"),
    path("options/<int:pk>/changelog/", ObjectChangeLogView.as_view(), name="dhcpoption_changelog", kwargs={"model": models.DHCPOption}),
    path("options/<int:pk>/journal/", ObjectJournalView.as_view(), name="dhcpoption_journal", kwargs={"model": models.DHCPOption}),
]
