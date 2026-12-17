from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class EscrowDirectDeliveryInput:
    """직접 전달 입력 정보
    """
    received_at: str
    """수령 시각
    (RFC 3339 date-time)
    """
    receiver_name: str
    """수령인
    """
    receiver_relation: Optional[str] = field(default=None)
    """구매자와의 관계
    """


def _serialize_escrow_direct_delivery_input(obj: EscrowDirectDeliveryInput) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["receivedAt"] = obj.received_at
    entity["receiverName"] = obj.receiver_name
    if obj.receiver_relation is not None:
        entity["receiverRelation"] = obj.receiver_relation
    return entity


def _deserialize_escrow_direct_delivery_input(obj: Any) -> EscrowDirectDeliveryInput:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "receivedAt" not in obj:
        raise KeyError("Missing required field 'receivedAt'")
    received_at = obj["receivedAt"]
    if not isinstance(received_at, str):
        raise ValueError("Expected str for received_at")
    if "receiverName" not in obj:
        raise KeyError("Missing required field 'receiverName'")
    receiver_name = obj["receiverName"]
    if not isinstance(receiver_name, str):
        raise ValueError("Expected str for receiver_name")
    if "receiverRelation" in obj:
        receiver_relation = obj["receiverRelation"]
        if not isinstance(receiver_relation, str):
            raise ValueError("Expected str for receiver_relation")
    else:
        receiver_relation = None
    return EscrowDirectDeliveryInput(received_at, receiver_name, receiver_relation)
