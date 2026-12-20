# SPDX-License-Identifier: AGPL-3.0-or-later
from __future__ import annotations

from typing import TYPE_CHECKING

from netbox.api.viewsets import NetBoxModelViewSet

if TYPE_CHECKING:
    from utilities.querysets import RestrictedQuerySet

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
    queryset: RestrictedQuerySet[DHCPScope, DHCPScope] = DHCPScope.objects.prefetch_related("device", "prefix", "tags")
    serializer_class: type[DHCPScopeSerializer] = DHCPScopeSerializer
    filterset_class = filtersets.DHCPScopeFilterSet


class DHCPReservationViewSet(NetBoxModelViewSet):
    queryset: RestrictedQuerySet[DHCPReservation, DHCPReservation] = DHCPReservation.objects.prefetch_related(
        "scope", "scope__device", "tags"
    )
    serializer_class: type[DHCPReservationSerializer] = DHCPReservationSerializer
    filterset_class = filtersets.DHCPReservationFilterSet


class DHCPOptionViewSet(NetBoxModelViewSet):
    queryset: RestrictedQuerySet[DHCPOption, DHCPOption] = DHCPOption.objects.prefetch_related("scope", "tags")
    serializer_class: type[DHCPOptionSerializer] = DHCPOptionSerializer
    filterset_class = filtersets.DHCPOptionFilterSet


class DHCPBootEntryViewSet(NetBoxModelViewSet):
    queryset: RestrictedQuerySet[DHCPBootEntry, DHCPBootEntry] = DHCPBootEntry.objects.prefetch_related("scope", "tags")
    serializer_class: type[DHCPBootEntrySerializer] = DHCPBootEntrySerializer
    filterset_class = filtersets.DHCPBootEntryFilterSet


class DHCPv6SubnetViewSet(NetBoxModelViewSet):
    queryset: RestrictedQuerySet[DHCPv6Subnet, DHCPv6Subnet] = DHCPv6Subnet.objects.prefetch_related(
        "device", "prefix", "tags"
    )
    serializer_class: type[DHCPv6SubnetSerializer] = DHCPv6SubnetSerializer
    filterset_class = filtersets.DHCPv6SubnetFilterSet


class DHCPv6ReservationViewSet(NetBoxModelViewSet):
    queryset: RestrictedQuerySet[DHCPv6Reservation, DHCPv6Reservation] = DHCPv6Reservation.objects.prefetch_related(
        "subnet", "subnet__device", "tags"
    )
    serializer_class: type[DHCPv6ReservationSerializer] = DHCPv6ReservationSerializer
    filterset_class = filtersets.DHCPv6ReservationFilterSet


class DHCPv6PDPoolViewSet(NetBoxModelViewSet):
    queryset: RestrictedQuerySet[DHCPv6PDPool, DHCPv6PDPool] = DHCPv6PDPool.objects.prefetch_related(
        "subnet", "subnet__device", "tags"
    )
    serializer_class: type[DHCPv6PDPoolSerializer] = DHCPv6PDPoolSerializer
    filterset_class = filtersets.DHCPv6PDPoolFilterSet


class DHCPv6PeerViewSet(NetBoxModelViewSet):
    queryset: RestrictedQuerySet[DHCPv6Peer, DHCPv6Peer] = DHCPv6Peer.objects.prefetch_related("device", "tags")
    serializer_class: type[DHCPv6PeerSerializer] = DHCPv6PeerSerializer
    filterset_class = filtersets.DHCPv6PeerFilterSet
