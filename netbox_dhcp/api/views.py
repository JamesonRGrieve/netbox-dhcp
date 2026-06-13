# SPDX-License-Identifier: AGPL-3.0-or-later
from netbox.api.viewsets import NetBoxModelViewSet
from .. import filtersets
from ..models import DHCPOption, DHCPReservation, DHCPScope
from .serializers import DHCPOptionSerializer, DHCPReservationSerializer, DHCPScopeSerializer


class DHCPScopeViewSet(NetBoxModelViewSet):
    queryset = DHCPScope.objects.prefetch_related("device", "prefix", "tags")
    serializer_class = DHCPScopeSerializer
    filterset_class = filtersets.DHCPScopeFilterSet


class DHCPReservationViewSet(NetBoxModelViewSet):
    queryset = DHCPReservation.objects.prefetch_related("scope", "scope__device", "tags")
    serializer_class = DHCPReservationSerializer
    filterset_class = filtersets.DHCPReservationFilterSet


class DHCPOptionViewSet(NetBoxModelViewSet):
    queryset = DHCPOption.objects.prefetch_related("scope", "tags")
    serializer_class = DHCPOptionSerializer
    filterset_class = filtersets.DHCPOptionFilterSet
