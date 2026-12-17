from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ..payment.escrow_product import EscrowProduct, _deserialize_escrow_product, _serialize_escrow_product

@dataclass
class EscrowDetails:
    """에스크로 거래 상세
    """
    id: str
    """에스크로 거래 아이디
    """
    status: str
    """거래 상태
    """
    opened_at: str
    """거래 개설 시각
    (RFC 3339 date-time)
    """
    products: list[EscrowProduct]
    """에스크로 상품 목록
    """
    delivery_ids: list[str]
    """배송 아이디 목록
    """
    confirm_type: Optional[str] = field(default=None)
    """구매확정 유형
    """
    confirmed_at: Optional[str] = field(default=None)
    """구매확정 시각
    (RFC 3339 date-time)
    """
    cancel_type: Optional[str] = field(default=None)
    """취소 유형
    """
    canceled_at: Optional[str] = field(default=None)
    """취소 시각
    (RFC 3339 date-time)
    """
    cancel_requested_at: Optional[str] = field(default=None)
    """취소 요청 시각
    (RFC 3339 date-time)
    """


def _serialize_escrow_details(obj: EscrowDetails) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["id"] = obj.id
    entity["status"] = obj.status
    entity["openedAt"] = obj.opened_at
    entity["products"] = list(map(_serialize_escrow_product, obj.products))
    entity["deliveryIds"] = obj.delivery_ids
    if obj.confirm_type is not None:
        entity["confirmType"] = obj.confirm_type
    if obj.confirmed_at is not None:
        entity["confirmedAt"] = obj.confirmed_at
    if obj.cancel_type is not None:
        entity["cancelType"] = obj.cancel_type
    if obj.canceled_at is not None:
        entity["canceledAt"] = obj.canceled_at
    if obj.cancel_requested_at is not None:
        entity["cancelRequestedAt"] = obj.cancel_requested_at
    return entity


def _deserialize_escrow_details(obj: Any) -> EscrowDetails:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "id" not in obj:
        raise KeyError("Missing required field 'id'")
    id = obj["id"]
    if not isinstance(id, str):
        raise ValueError("Expected str for id")
    if "status" not in obj:
        raise KeyError("Missing required field 'status'")
    status = obj["status"]
    if not isinstance(status, str):
        raise ValueError("Expected str for status")
    if "openedAt" not in obj:
        raise KeyError("Missing required field 'openedAt'")
    opened_at = obj["openedAt"]
    if not isinstance(opened_at, str):
        raise ValueError("Expected str for opened_at")
    if "products" not in obj:
        raise KeyError("Missing required field 'products'")
    products = obj["products"]
    if not isinstance(products, list):
        raise ValueError("Expected list for products")
    for i, item in enumerate(products):
        item = _deserialize_escrow_product(item)
        products[i] = item
    if "deliveryIds" not in obj:
        raise KeyError("Missing required field 'deliveryIds'")
    delivery_ids = obj["deliveryIds"]
    if not isinstance(delivery_ids, list):
        raise ValueError("Expected list for delivery_ids")
    for i, item in enumerate(delivery_ids):
        if not isinstance(item, str):
            raise ValueError("Expected str for item")
    if "confirmType" in obj:
        confirm_type = obj["confirmType"]
        if not isinstance(confirm_type, str):
            raise ValueError("Expected str for confirm_type")
    else:
        confirm_type = None
    if "confirmedAt" in obj:
        confirmed_at = obj["confirmedAt"]
        if not isinstance(confirmed_at, str):
            raise ValueError("Expected str for confirmed_at")
    else:
        confirmed_at = None
    if "cancelType" in obj:
        cancel_type = obj["cancelType"]
        if not isinstance(cancel_type, str):
            raise ValueError("Expected str for cancel_type")
    else:
        cancel_type = None
    if "canceledAt" in obj:
        canceled_at = obj["canceledAt"]
        if not isinstance(canceled_at, str):
            raise ValueError("Expected str for canceled_at")
    else:
        canceled_at = None
    if "cancelRequestedAt" in obj:
        cancel_requested_at = obj["cancelRequestedAt"]
        if not isinstance(cancel_requested_at, str):
            raise ValueError("Expected str for cancel_requested_at")
    else:
        cancel_requested_at = None
    return EscrowDetails(id, status, opened_at, products, delivery_ids, confirm_type, confirmed_at, cancel_type, canceled_at, cancel_requested_at)
