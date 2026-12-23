from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field
from ...common.subscription_invoice_status import SubscriptionInvoiceStatus, _deserialize_subscription_invoice_status, _serialize_subscription_invoice_status

@dataclass
class SubscriptionInvoiceStatusCount:
    """구독 인보이스 상태별 건수
    """
    status: SubscriptionInvoiceStatus
    """인보이스 상태
    """
    count: int
    """건수
    (int64)
    """


def _serialize_subscription_invoice_status_count(obj: SubscriptionInvoiceStatusCount) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["status"] = _serialize_subscription_invoice_status(obj.status)
    entity["count"] = obj.count
    return entity


def _deserialize_subscription_invoice_status_count(obj: Any) -> SubscriptionInvoiceStatusCount:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "status" not in obj:
        raise KeyError("Missing required field 'status'")
    status = obj["status"]
    status = _deserialize_subscription_invoice_status(status)
    if "count" not in obj:
        raise KeyError("Missing required field 'count'")
    count = obj["count"]
    if not isinstance(count, int):
        raise ValueError("Expected int for count")
    return SubscriptionInvoiceStatusCount(status, count)
