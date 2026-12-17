from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ..payment.escrow_direct_delivery_input import EscrowDirectDeliveryInput, _deserialize_escrow_direct_delivery_input, _serialize_escrow_direct_delivery_input
from ..payment.escrow_shipment_input import EscrowShipmentInput, _deserialize_escrow_shipment_input, _serialize_escrow_shipment_input

@dataclass
class ModifyEscrowDeliveryBody:
    """상품별 배송 수정 입력 정보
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


def _serialize_modify_escrow_delivery_body(obj: ModifyEscrowDeliveryBody) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    if obj.store_id is not None:
        entity["storeId"] = obj.store_id
    if obj.shipment is not None:
        entity["shipment"] = _serialize_escrow_shipment_input(obj.shipment)
    if obj.direct is not None:
        entity["direct"] = _serialize_escrow_direct_delivery_input(obj.direct)
    return entity


def _deserialize_modify_escrow_delivery_body(obj: Any) -> ModifyEscrowDeliveryBody:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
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
    return ModifyEscrowDeliveryBody(store_id, shipment, direct)
