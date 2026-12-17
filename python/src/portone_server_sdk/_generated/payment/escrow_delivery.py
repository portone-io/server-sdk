from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ..payment.escrow_direct_delivery import EscrowDirectDelivery, _deserialize_escrow_direct_delivery, _serialize_escrow_direct_delivery
from ..payment.escrow_shipment import EscrowShipment, _deserialize_escrow_shipment, _serialize_escrow_shipment

@dataclass
class EscrowDelivery:
    """상품별 배송 정보
    """
    id: str
    """배송 아이디
    """
    product_id: str
    """에스크로 상품 아이디
    """
    status: str
    """배송 상태
    """
    completed_at: Optional[str] = field(default=None)
    """배송완료 시각
    (RFC 3339 date-time)
    """
    submitted_at: Optional[str] = field(default=None)
    """배송 정보 제출 시각
    (RFC 3339 date-time)
    """
    shipment: Optional[EscrowShipment] = field(default=None)
    """택배 정보
    """
    direct: Optional[EscrowDirectDelivery] = field(default=None)
    """직접 전달 정보
    """


def _serialize_escrow_delivery(obj: EscrowDelivery) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["id"] = obj.id
    entity["productId"] = obj.product_id
    entity["status"] = obj.status
    if obj.completed_at is not None:
        entity["completedAt"] = obj.completed_at
    if obj.submitted_at is not None:
        entity["submittedAt"] = obj.submitted_at
    if obj.shipment is not None:
        entity["shipment"] = _serialize_escrow_shipment(obj.shipment)
    if obj.direct is not None:
        entity["direct"] = _serialize_escrow_direct_delivery(obj.direct)
    return entity


def _deserialize_escrow_delivery(obj: Any) -> EscrowDelivery:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "id" not in obj:
        raise KeyError("Missing required field 'id'")
    id = obj["id"]
    if not isinstance(id, str):
        raise ValueError("Expected str for id")
    if "productId" not in obj:
        raise KeyError("Missing required field 'productId'")
    product_id = obj["productId"]
    if not isinstance(product_id, str):
        raise ValueError("Expected str for product_id")
    if "status" not in obj:
        raise KeyError("Missing required field 'status'")
    status = obj["status"]
    if not isinstance(status, str):
        raise ValueError("Expected str for status")
    if "completedAt" in obj:
        completed_at = obj["completedAt"]
        if not isinstance(completed_at, str):
            raise ValueError("Expected str for completed_at")
    else:
        completed_at = None
    if "submittedAt" in obj:
        submitted_at = obj["submittedAt"]
        if not isinstance(submitted_at, str):
            raise ValueError("Expected str for submitted_at")
    else:
        submitted_at = None
    if "shipment" in obj:
        shipment = obj["shipment"]
        shipment = _deserialize_escrow_shipment(shipment)
    else:
        shipment = None
    if "direct" in obj:
        direct = obj["direct"]
        direct = _deserialize_escrow_direct_delivery(direct)
    else:
        direct = None
    return EscrowDelivery(id, product_id, status, completed_at, submitted_at, shipment, direct)
