from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ..common.pg_provider import PgProvider, _deserialize_pg_provider, _serialize_pg_provider

@dataclass
class SmartRoutingAvoidedPgProvider:
    """스마트 라우팅 제외 PG사

    스마트 라우팅 그룹으로 요청한 결제에서 제외하는 PG사
    """
    pg_provider: PgProvider
    """PG사
    """
    until: Optional[str] = field(default=None)
    """제외 만료 시점

    값이 없으면 해제할 때까지 제외합니다.
    (RFC 3339 date-time)
    """


def _serialize_smart_routing_avoided_pg_provider(obj: SmartRoutingAvoidedPgProvider) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["pgProvider"] = _serialize_pg_provider(obj.pg_provider)
    if obj.until is not None:
        entity["until"] = obj.until
    return entity


def _deserialize_smart_routing_avoided_pg_provider(obj: Any) -> SmartRoutingAvoidedPgProvider:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "pgProvider" not in obj:
        raise KeyError("Missing required field 'pgProvider'")
    pg_provider = obj["pgProvider"]
    pg_provider = _deserialize_pg_provider(pg_provider)
    if "until" in obj:
        until = obj["until"]
        if not isinstance(until, str):
            raise ValueError("Expected str for until")
    else:
        until = None
    return SmartRoutingAvoidedPgProvider(pg_provider, until)
