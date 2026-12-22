from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ...common.subscription_invoice_status import SubscriptionInvoiceStatus, _deserialize_subscription_invoice_status, _serialize_subscription_invoice_status

@dataclass
class SubscriptionInvoiceStatusNotAllowedError:
    """현재 인보이스 상태에서 허용되지 않는 요청인 경우
    """
    status: SubscriptionInvoiceStatus
    """현재 인보이스 상태
    """
    message: Optional[str] = field(default=None)


def _serialize_subscription_invoice_status_not_allowed_error(obj: SubscriptionInvoiceStatusNotAllowedError) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["type"] = "SUBSCRIPTION_INVOICE_STATUS_NOT_ALLOWED"
    entity["status"] = _serialize_subscription_invoice_status(obj.status)
    if obj.message is not None:
        entity["message"] = obj.message
    return entity


def _deserialize_subscription_invoice_status_not_allowed_error(obj: Any) -> SubscriptionInvoiceStatusNotAllowedError:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "type" not in obj:
        raise KeyError("Missing required field 'type'")
    type = obj["type"]
    if type != "SUBSCRIPTION_INVOICE_STATUS_NOT_ALLOWED":
        raise ValueError("Expected 'SUBSCRIPTION_INVOICE_STATUS_NOT_ALLOWED' for type")
    if "status" not in obj:
        raise KeyError("Missing required field 'status'")
    status = obj["status"]
    status = _deserialize_subscription_invoice_status(status)
    if "message" in obj:
        message = obj["message"]
        if not isinstance(message, str):
            raise ValueError("Expected str for message")
    else:
        message = None
    return SubscriptionInvoiceStatusNotAllowedError(status, message)
