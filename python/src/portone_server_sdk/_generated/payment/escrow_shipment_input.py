from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class EscrowShipmentInput:
    """택배 배송 입력 정보
    """
    carrier_code: Optional[str] = field(default=None)
    """PG 택배사 코드
    """
    tracking_number: Optional[str] = field(default=None)
    """송장번호
    """
    shipped_at: Optional[str] = field(default=None)
    """발송 시각
    (RFC 3339 date-time)
    """


def _serialize_escrow_shipment_input(obj: EscrowShipmentInput) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    if obj.carrier_code is not None:
        entity["carrierCode"] = obj.carrier_code
    if obj.tracking_number is not None:
        entity["trackingNumber"] = obj.tracking_number
    if obj.shipped_at is not None:
        entity["shippedAt"] = obj.shipped_at
    return entity


def _deserialize_escrow_shipment_input(obj: Any) -> EscrowShipmentInput:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "carrierCode" in obj:
        carrier_code = obj["carrierCode"]
        if not isinstance(carrier_code, str):
            raise ValueError("Expected str for carrier_code")
    else:
        carrier_code = None
    if "trackingNumber" in obj:
        tracking_number = obj["trackingNumber"]
        if not isinstance(tracking_number, str):
            raise ValueError("Expected str for tracking_number")
    else:
        tracking_number = None
    if "shippedAt" in obj:
        shipped_at = obj["shippedAt"]
        if not isinstance(shipped_at, str):
            raise ValueError("Expected str for shipped_at")
    else:
        shipped_at = None
    return EscrowShipmentInput(carrier_code, tracking_number, shipped_at)
