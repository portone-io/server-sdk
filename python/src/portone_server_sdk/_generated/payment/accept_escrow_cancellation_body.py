from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class AcceptEscrowCancellationBody:
    """에스크로 취소 요청 수락 입력 정보
    """
    idempotency_key: str
    """재시도할 때도 같은 값을 사용하는 멱등키
    """
    store_id: Optional[str] = field(default=None)
    """상점 아이디
    """
    reason: Optional[str] = field(default=None)
    """취소 사유
    """


def _serialize_accept_escrow_cancellation_body(obj: AcceptEscrowCancellationBody) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["idempotencyKey"] = obj.idempotency_key
    if obj.store_id is not None:
        entity["storeId"] = obj.store_id
    if obj.reason is not None:
        entity["reason"] = obj.reason
    return entity


def _deserialize_accept_escrow_cancellation_body(obj: Any) -> AcceptEscrowCancellationBody:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "idempotencyKey" not in obj:
        raise KeyError("Missing required field 'idempotencyKey'")
    idempotency_key = obj["idempotencyKey"]
    if not isinstance(idempotency_key, str):
        raise ValueError("Expected str for idempotency_key")
    if "storeId" in obj:
        store_id = obj["storeId"]
        if not isinstance(store_id, str):
            raise ValueError("Expected str for store_id")
    else:
        store_id = None
    if "reason" in obj:
        reason = obj["reason"]
        if not isinstance(reason, str):
            raise ValueError("Expected str for reason")
    else:
        reason = None
    return AcceptEscrowCancellationBody(idempotency_key, store_id, reason)
