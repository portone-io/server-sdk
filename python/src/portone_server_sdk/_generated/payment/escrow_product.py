from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class EscrowProduct:
    """에스크로 상품
    """
    id: str
    """배송 등록에 사용하는 상품 아이디
    """
    ref_product_id: str
    """결제 요청 상품 아이디
    """
    name: str
    """상품명
    """
    quantity: int
    """수량
    (int32)
    """


def _serialize_escrow_product(obj: EscrowProduct) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["id"] = obj.id
    entity["refProductId"] = obj.ref_product_id
    entity["name"] = obj.name
    entity["quantity"] = obj.quantity
    return entity


def _deserialize_escrow_product(obj: Any) -> EscrowProduct:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "id" not in obj:
        raise KeyError("Missing required field 'id'")
    id = obj["id"]
    if not isinstance(id, str):
        raise ValueError("Expected str for id")
    if "refProductId" not in obj:
        raise KeyError("Missing required field 'refProductId'")
    ref_product_id = obj["refProductId"]
    if not isinstance(ref_product_id, str):
        raise ValueError("Expected str for ref_product_id")
    if "name" not in obj:
        raise KeyError("Missing required field 'name'")
    name = obj["name"]
    if not isinstance(name, str):
        raise ValueError("Expected str for name")
    if "quantity" not in obj:
        raise KeyError("Missing required field 'quantity'")
    quantity = obj["quantity"]
    if not isinstance(quantity, int):
        raise ValueError("Expected int for quantity")
    return EscrowProduct(id, ref_product_id, name, quantity)
