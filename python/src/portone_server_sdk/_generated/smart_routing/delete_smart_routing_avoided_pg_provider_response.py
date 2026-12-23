from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class DeleteSmartRoutingAvoidedPgProviderResponse:
    """스마트 라우팅 제외 PG사 해제 성공 응답
    """
    pass


def _serialize_delete_smart_routing_avoided_pg_provider_response(obj: DeleteSmartRoutingAvoidedPgProviderResponse) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    return entity


def _deserialize_delete_smart_routing_avoided_pg_provider_response(obj: Any) -> DeleteSmartRoutingAvoidedPgProviderResponse:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    return DeleteSmartRoutingAvoidedPgProviderResponse()
