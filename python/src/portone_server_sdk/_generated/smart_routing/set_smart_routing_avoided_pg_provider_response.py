from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class SetSmartRoutingAvoidedPgProviderResponse:
    """스마트 라우팅 제외 PG사 등록 성공 응답
    """
    pass


def _serialize_set_smart_routing_avoided_pg_provider_response(obj: SetSmartRoutingAvoidedPgProviderResponse) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    return entity


def _deserialize_set_smart_routing_avoided_pg_provider_response(obj: Any) -> SetSmartRoutingAvoidedPgProviderResponse:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    return SetSmartRoutingAvoidedPgProviderResponse()
