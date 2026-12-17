from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class EscrowShipment:
    """에스크로 택배 정보
    """
    carrier_code: str
    """택배사 코드
    """
    carrier_name: str
    """택배사명
    """
    tracking_number: str
    """송장번호
    """
    shipped_at: str
    """발송 시각
    (RFC 3339 date-time)
    """


def _serialize_escrow_shipment(obj: EscrowShipment) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["carrierCode"] = obj.carrier_code
    entity["carrierName"] = obj.carrier_name
    entity["trackingNumber"] = obj.tracking_number
    entity["shippedAt"] = obj.shipped_at
    return entity


def _deserialize_escrow_shipment(obj: Any) -> EscrowShipment:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "carrierCode" not in obj:
        raise KeyError("Missing required field 'carrierCode'")
    carrier_code = obj["carrierCode"]
    if not isinstance(carrier_code, str):
        raise ValueError("Expected str for carrier_code")
    if "carrierName" not in obj:
        raise KeyError("Missing required field 'carrierName'")
    carrier_name = obj["carrierName"]
    if not isinstance(carrier_name, str):
        raise ValueError("Expected str for carrier_name")
    if "trackingNumber" not in obj:
        raise KeyError("Missing required field 'trackingNumber'")
    tracking_number = obj["trackingNumber"]
    if not isinstance(tracking_number, str):
        raise ValueError("Expected str for tracking_number")
    if "shippedAt" not in obj:
        raise KeyError("Missing required field 'shippedAt'")
    shipped_at = obj["shippedAt"]
    if not isinstance(shipped_at, str):
        raise ValueError("Expected str for shipped_at")
    return EscrowShipment(carrier_code, carrier_name, tracking_number, shipped_at)
