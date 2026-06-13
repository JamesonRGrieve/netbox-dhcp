# SPDX-License-Identifier: AGPL-3.0-or-later
from netbox.views import generic
from . import filtersets, forms, models, tables


class DHCPScopeView(generic.ObjectView):
    queryset = models.DHCPScope.objects.all()


class DHCPScopeListView(generic.ObjectListView):
    queryset = models.DHCPScope.objects.all()
    table = tables.DHCPScopeTable
    filterset = filtersets.DHCPScopeFilterSet
    filterset_form = forms.DHCPScopeFilterForm


class DHCPScopeEditView(generic.ObjectEditView):
    queryset = models.DHCPScope.objects.all()
    form = forms.DHCPScopeForm


class DHCPScopeDeleteView(generic.ObjectDeleteView):
    queryset = models.DHCPScope.objects.all()


class DHCPScopeBulkDeleteView(generic.BulkDeleteView):
    queryset = models.DHCPScope.objects.all()
    table = tables.DHCPScopeTable


class DHCPReservationView(generic.ObjectView):
    queryset = models.DHCPReservation.objects.all()


class DHCPReservationListView(generic.ObjectListView):
    queryset = models.DHCPReservation.objects.all()
    table = tables.DHCPReservationTable
    filterset = filtersets.DHCPReservationFilterSet
    filterset_form = forms.DHCPReservationFilterForm


class DHCPReservationEditView(generic.ObjectEditView):
    queryset = models.DHCPReservation.objects.all()
    form = forms.DHCPReservationForm


class DHCPReservationDeleteView(generic.ObjectDeleteView):
    queryset = models.DHCPReservation.objects.all()


class DHCPReservationBulkDeleteView(generic.BulkDeleteView):
    queryset = models.DHCPReservation.objects.all()
    table = tables.DHCPReservationTable


class DHCPOptionView(generic.ObjectView):
    queryset = models.DHCPOption.objects.all()


class DHCPOptionListView(generic.ObjectListView):
    queryset = models.DHCPOption.objects.all()
    table = tables.DHCPOptionTable
    filterset = filtersets.DHCPOptionFilterSet
    filterset_form = forms.DHCPOptionFilterForm


class DHCPOptionEditView(generic.ObjectEditView):
    queryset = models.DHCPOption.objects.all()
    form = forms.DHCPOptionForm


class DHCPOptionDeleteView(generic.ObjectDeleteView):
    queryset = models.DHCPOption.objects.all()


class DHCPOptionBulkDeleteView(generic.BulkDeleteView):
    queryset = models.DHCPOption.objects.all()
    table = tables.DHCPOptionTable
