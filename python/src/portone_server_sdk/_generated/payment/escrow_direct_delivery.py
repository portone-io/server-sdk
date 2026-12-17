from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class EscrowDirectDelivery:
    """직접 전달 정보
    """
    receiver_name: str
    """수령인
    """
    receiver_relation: str
    """구매자와의 관계
    """


def _serialize_escrow_direct_delivery(obj: EscrowDirectDelivery) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["receiverName"] = obj.receiver_name
    entity["receiverRelation"] = obj.receiver_relation
    return entity


def _deserialize_escrow_direct_delivery(obj: Any) -> EscrowDirectDelivery:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "receiverName" not in obj:
        raise KeyError("Missing required field 'receiverName'")
    receiver_name = obj["receiverName"]
    if not isinstance(receiver_name, str):
        raise ValueError("Expected str for receiver_name")
    if "receiverRelation" not in obj:
        raise KeyError("Missing required field 'receiverRelation'")
    receiver_relation = obj["receiverRelation"]
    if not isinstance(receiver_relation, str):
        raise ValueError("Expected str for receiver_relation")
    return EscrowDirectDelivery(receiver_name, receiver_relation)
