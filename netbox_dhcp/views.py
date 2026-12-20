# SPDX-License-Identifier: AGPL-3.0-or-later
from __future__ import annotations

from django.db.models import QuerySet
from netbox.views import generic

from . import filtersets, forms, models, tables


class DHCPScopeView(generic.ObjectView):
    queryset: QuerySet[models.DHCPScope] = models.DHCPScope.objects.all()


class DHCPScopeListView(generic.ObjectListView):
    queryset: QuerySet[models.DHCPScope] = models.DHCPScope.objects.all()
    table = tables.DHCPScopeTable
    filterset = filtersets.DHCPScopeFilterSet
    filterset_form = forms.DHCPScopeFilterForm


class DHCPScopeEditView(generic.ObjectEditView):
    queryset: QuerySet[models.DHCPScope] = models.DHCPScope.objects.all()
    form = forms.DHCPScopeForm


class DHCPScopeDeleteView(generic.ObjectDeleteView):
    queryset: QuerySet[models.DHCPScope] = models.DHCPScope.objects.all()


class DHCPScopeBulkDeleteView(generic.BulkDeleteView):
    queryset: QuerySet[models.DHCPScope] = models.DHCPScope.objects.all()
    table = tables.DHCPScopeTable


class DHCPReservationView(generic.ObjectView):
    queryset: QuerySet[models.DHCPReservation] = models.DHCPReservation.objects.all()


class DHCPReservationListView(generic.ObjectListView):
    queryset: QuerySet[models.DHCPReservation] = models.DHCPReservation.objects.all()
    table = tables.DHCPReservationTable
    filterset = filtersets.DHCPReservationFilterSet
    filterset_form = forms.DHCPReservationFilterForm


class DHCPReservationEditView(generic.ObjectEditView):
    queryset: QuerySet[models.DHCPReservation] = models.DHCPReservation.objects.all()
    form = forms.DHCPReservationForm


class DHCPReservationDeleteView(generic.ObjectDeleteView):
    queryset: QuerySet[models.DHCPReservation] = models.DHCPReservation.objects.all()


class DHCPReservationBulkDeleteView(generic.BulkDeleteView):
    queryset: QuerySet[models.DHCPReservation] = models.DHCPReservation.objects.all()
    table = tables.DHCPReservationTable


class DHCPOptionView(generic.ObjectView):
    queryset: QuerySet[models.DHCPOption] = models.DHCPOption.objects.all()


class DHCPOptionListView(generic.ObjectListView):
    queryset: QuerySet[models.DHCPOption] = models.DHCPOption.objects.all()
    table = tables.DHCPOptionTable
    filterset = filtersets.DHCPOptionFilterSet
    filterset_form = forms.DHCPOptionFilterForm


class DHCPOptionEditView(generic.ObjectEditView):
    queryset: QuerySet[models.DHCPOption] = models.DHCPOption.objects.all()
    form = forms.DHCPOptionForm


class DHCPOptionDeleteView(generic.ObjectDeleteView):
    queryset: QuerySet[models.DHCPOption] = models.DHCPOption.objects.all()


class DHCPOptionBulkDeleteView(generic.BulkDeleteView):
    queryset: QuerySet[models.DHCPOption] = models.DHCPOption.objects.all()
    table = tables.DHCPOptionTable


class DHCPBootEntryView(generic.ObjectView):
    queryset: QuerySet[models.DHCPBootEntry] = models.DHCPBootEntry.objects.all()


class DHCPBootEntryListView(generic.ObjectListView):
    queryset: QuerySet[models.DHCPBootEntry] = models.DHCPBootEntry.objects.all()
    table = tables.DHCPBootEntryTable
    filterset = filtersets.DHCPBootEntryFilterSet
    filterset_form = forms.DHCPBootEntryFilterForm


class DHCPBootEntryEditView(generic.ObjectEditView):
    queryset: QuerySet[models.DHCPBootEntry] = models.DHCPBootEntry.objects.all()
    form = forms.DHCPBootEntryForm


class DHCPBootEntryDeleteView(generic.ObjectDeleteView):
    queryset: QuerySet[models.DHCPBootEntry] = models.DHCPBootEntry.objects.all()


class DHCPBootEntryBulkDeleteView(generic.BulkDeleteView):
    queryset: QuerySet[models.DHCPBootEntry] = models.DHCPBootEntry.objects.all()
    table = tables.DHCPBootEntryTable


class DHCPv6SubnetView(generic.ObjectView):
    queryset: QuerySet[models.DHCPv6Subnet] = models.DHCPv6Subnet.objects.all()


class DHCPv6SubnetListView(generic.ObjectListView):
    queryset: QuerySet[models.DHCPv6Subnet] = models.DHCPv6Subnet.objects.all()
    table = tables.DHCPv6SubnetTable
    filterset = filtersets.DHCPv6SubnetFilterSet
    filterset_form = forms.DHCPv6SubnetFilterForm


class DHCPv6SubnetEditView(generic.ObjectEditView):
    queryset: QuerySet[models.DHCPv6Subnet] = models.DHCPv6Subnet.objects.all()
    form = forms.DHCPv6SubnetForm


class DHCPv6SubnetDeleteView(generic.ObjectDeleteView):
    queryset: QuerySet[models.DHCPv6Subnet] = models.DHCPv6Subnet.objects.all()


class DHCPv6SubnetBulkDeleteView(generic.BulkDeleteView):
    queryset: QuerySet[models.DHCPv6Subnet] = models.DHCPv6Subnet.objects.all()
    table = tables.DHCPv6SubnetTable


class DHCPv6ReservationView(generic.ObjectView):
    queryset: QuerySet[models.DHCPv6Reservation] = models.DHCPv6Reservation.objects.all()


class DHCPv6ReservationListView(generic.ObjectListView):
    queryset: QuerySet[models.DHCPv6Reservation] = models.DHCPv6Reservation.objects.all()
    table = tables.DHCPv6ReservationTable
    filterset = filtersets.DHCPv6ReservationFilterSet
    filterset_form = forms.DHCPv6ReservationFilterForm


class DHCPv6ReservationEditView(generic.ObjectEditView):
    queryset: QuerySet[models.DHCPv6Reservation] = models.DHCPv6Reservation.objects.all()
    form = forms.DHCPv6ReservationForm


class DHCPv6ReservationDeleteView(generic.ObjectDeleteView):
    queryset: QuerySet[models.DHCPv6Reservation] = models.DHCPv6Reservation.objects.all()


class DHCPv6ReservationBulkDeleteView(generic.BulkDeleteView):
    queryset: QuerySet[models.DHCPv6Reservation] = models.DHCPv6Reservation.objects.all()
    table = tables.DHCPv6ReservationTable


class DHCPv6PDPoolView(generic.ObjectView):
    queryset: QuerySet[models.DHCPv6PDPool] = models.DHCPv6PDPool.objects.all()


class DHCPv6PDPoolListView(generic.ObjectListView):
    queryset: QuerySet[models.DHCPv6PDPool] = models.DHCPv6PDPool.objects.all()
    table = tables.DHCPv6PDPoolTable
    filterset = filtersets.DHCPv6PDPoolFilterSet
    filterset_form = forms.DHCPv6PDPoolFilterForm


class DHCPv6PDPoolEditView(generic.ObjectEditView):
    queryset: QuerySet[models.DHCPv6PDPool] = models.DHCPv6PDPool.objects.all()
    form = forms.DHCPv6PDPoolForm


class DHCPv6PDPoolDeleteView(generic.ObjectDeleteView):
    queryset: QuerySet[models.DHCPv6PDPool] = models.DHCPv6PDPool.objects.all()


class DHCPv6PDPoolBulkDeleteView(generic.BulkDeleteView):
    queryset: QuerySet[models.DHCPv6PDPool] = models.DHCPv6PDPool.objects.all()
    table = tables.DHCPv6PDPoolTable


class DHCPv6PeerView(generic.ObjectView):
    queryset: QuerySet[models.DHCPv6Peer] = models.DHCPv6Peer.objects.all()


class DHCPv6PeerListView(generic.ObjectListView):
    queryset: QuerySet[models.DHCPv6Peer] = models.DHCPv6Peer.objects.all()
    table = tables.DHCPv6PeerTable
    filterset = filtersets.DHCPv6PeerFilterSet
    filterset_form = forms.DHCPv6PeerFilterForm


class DHCPv6PeerEditView(generic.ObjectEditView):
    queryset: QuerySet[models.DHCPv6Peer] = models.DHCPv6Peer.objects.all()
    form = forms.DHCPv6PeerForm


class DHCPv6PeerDeleteView(generic.ObjectDeleteView):
    queryset: QuerySet[models.DHCPv6Peer] = models.DHCPv6Peer.objects.all()


class DHCPv6PeerBulkDeleteView(generic.BulkDeleteView):
    queryset: QuerySet[models.DHCPv6Peer] = models.DHCPv6Peer.objects.all()
    table = tables.DHCPv6PeerTable
