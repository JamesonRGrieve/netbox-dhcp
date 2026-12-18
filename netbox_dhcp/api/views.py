# SPDX-License-Identifier: AGPL-3.0-or-later
from netbox.api.viewsets import NetBoxModelViewSet

from .. import filtersets
from ..models import (
    DHCPBootEntry,
    DHCPOption,
    DHCPReservation,
    DHCPScope,
    DHCPv6PDPool,
    DHCPv6Peer,
    DHCPv6Reservation,
    DHCPv6Subnet,
)
from .serializers import (
    DHCPBootEntrySerializer,
    DHCPOptionSerializer,
    DHCPReservationSerializer,
    DHCPScopeSerializer,
    DHCPv6PDPoolSerializer,
    DHCPv6PeerSerializer,
    DHCPv6ReservationSerializer,
    DHCPv6SubnetSerializer,
)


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


class DHCPBootEntryViewSet(NetBoxModelViewSet):
    queryset = DHCPBootEntry.objects.prefetch_related("scope", "tags")
    serializer_class = DHCPBootEntrySerializer
    filterset_class = filtersets.DHCPBootEntryFilterSet


class DHCPv6SubnetViewSet(NetBoxModelViewSet):
    queryset = DHCPv6Subnet.objects.prefetch_related("device", "prefix", "tags")
    serializer_class = DHCPv6SubnetSerializer
    filterset_class = filtersets.DHCPv6SubnetFilterSet


class DHCPv6ReservationViewSet(NetBoxModelViewSet):
    queryset = DHCPv6Reservation.objects.prefetch_related("subnet", "subnet__device", "tags")
    serializer_class = DHCPv6ReservationSerializer
    filterset_class = filtersets.DHCPv6ReservationFilterSet


class DHCPv6PDPoolViewSet(NetBoxModelViewSet):
    queryset = DHCPv6PDPool.objects.prefetch_related("subnet", "subnet__device", "tags")
    serializer_class = DHCPv6PDPoolSerializer
    filterset_class = filtersets.DHCPv6PDPoolFilterSet


class DHCPv6PeerViewSet(NetBoxModelViewSet):
    queryset = DHCPv6Peer.objects.prefetch_related("device", "tags")
    serializer_class = DHCPv6PeerSerializer
    filterset_class = filtersets.DHCPv6PeerFilterSet
