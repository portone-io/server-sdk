from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field
from ..smart_routing.smart_routing_avoided_pg_provider import SmartRoutingAvoidedPgProvider, _deserialize_smart_routing_avoided_pg_provider, _serialize_smart_routing_avoided_pg_provider

@dataclass
class GetSmartRoutingAvoidedPgProvidersResponse:
    """스마트 라우팅 제외 PG사 다건 조회 성공 응답
    """
    items: list[SmartRoutingAvoidedPgProvider]
    """제외 중인 PG사 리스트
    """


def _serialize_get_smart_routing_avoided_pg_providers_response(obj: GetSmartRoutingAvoidedPgProvidersResponse) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["items"] = list(map(_serialize_smart_routing_avoided_pg_provider, obj.items))
    return entity


def _deserialize_get_smart_routing_avoided_pg_providers_response(obj: Any) -> GetSmartRoutingAvoidedPgProvidersResponse:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "items" not in obj:
        raise KeyError("Missing required field 'items'")
    items = obj["items"]
    if not isinstance(items, list):
        raise ValueError("Expected list for items")
    for i, item in enumerate(items):
        item = _deserialize_smart_routing_avoided_pg_provider(item)
        items[i] = item
    return GetSmartRoutingAvoidedPgProvidersResponse(items)
