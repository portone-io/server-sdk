from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class SetSmartRoutingAvoidedPgProviderBody:
    """스마트 라우팅 제외 PG사 등록 입력 정보
    """
    until: Optional[str] = field(default=None)
    """제외 만료 시점

    현재보다 이후 시점이어야 합니다. 값을 입력하지 않으면 해제할 때까지 제외합니다.
    (RFC 3339 date-time)
    """


def _serialize_set_smart_routing_avoided_pg_provider_body(obj: SetSmartRoutingAvoidedPgProviderBody) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    if obj.until is not None:
        entity["until"] = obj.until
    return entity


def _deserialize_set_smart_routing_avoided_pg_provider_body(obj: Any) -> SetSmartRoutingAvoidedPgProviderBody:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "until" in obj:
        until = obj["until"]
        if not isinstance(until, str):
            raise ValueError("Expected str for until")
    else:
        until = None
    return SetSmartRoutingAvoidedPgProviderBody(until)
