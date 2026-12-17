from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ..payment.escrow_direct_delivery_input import EscrowDirectDeliveryInput, _deserialize_escrow_direct_delivery_input, _serialize_escrow_direct_delivery_input
from ..payment.escrow_shipment_input import EscrowShipmentInput, _deserialize_escrow_shipment_input, _serialize_escrow_shipment_input

@dataclass
class RegisterEscrowDeliveryBody:
    """상품별 배송 등록 입력 정보
    """
    product_id: str
    """에스크로 거래 조회 결과의 상품 아이디
    """
    store_id: Optional[str] = field(default=None)
    """상점 아이디
    """
    shipment: Optional[EscrowShipmentInput] = field(default=None)
    """택배 정보
    """
    direct: Optional[EscrowDirectDeliveryInput] = field(default=None)
    """직접 전달 정보
    """


def _serialize_register_escrow_delivery_body(obj: RegisterEscrowDeliveryBody) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["productId"] = obj.product_id
    if obj.store_id is not None:
        entity["storeId"] = obj.store_id
    if obj.shipment is not None:
        entity["shipment"] = _serialize_escrow_shipment_input(obj.shipment)
    if obj.direct is not None:
        entity["direct"] = _serialize_escrow_direct_delivery_input(obj.direct)
    return entity


def _deserialize_register_escrow_delivery_body(obj: Any) -> RegisterEscrowDeliveryBody:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "productId" not in obj:
        raise KeyError("Missing required field 'productId'")
    product_id = obj["productId"]
    if not isinstance(product_id, str):
        raise ValueError("Expected str for product_id")
    if "storeId" in obj:
        store_id = obj["storeId"]
        if not isinstance(store_id, str):
            raise ValueError("Expected str for store_id")
    else:
        store_id = None
    if "shipment" in obj:
        shipment = obj["shipment"]
        shipment = _deserialize_escrow_shipment_input(shipment)
    else:
        shipment = None
    if "direct" in obj:
        direct = obj["direct"]
        direct = _deserialize_escrow_direct_delivery_input(direct)
    else:
        direct = None
    return RegisterEscrowDeliveryBody(product_id, store_id, shipment, direct)
