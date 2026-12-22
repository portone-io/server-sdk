from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class SubscriptionCustomerBulkFailureCustomerHasInvoices:
    """인보이스가 있는 고객을 삭제하려는 경우

    고객 삭제에서만 발생합니다. 고객·구독·빌링키는 그대로입니다.
    """
    message: Optional[str] = field(default=None)


def _serialize_subscription_customer_bulk_failure_customer_has_invoices(obj: SubscriptionCustomerBulkFailureCustomerHasInvoices) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["type"] = "SUBSCRIPTION_CUSTOMER_HAS_INVOICES"
    if obj.message is not None:
        entity["message"] = obj.message
    return entity


def _deserialize_subscription_customer_bulk_failure_customer_has_invoices(obj: Any) -> SubscriptionCustomerBulkFailureCustomerHasInvoices:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "type" not in obj:
        raise KeyError("Missing required field 'type'")
    type = obj["type"]
    if type != "SUBSCRIPTION_CUSTOMER_HAS_INVOICES":
        raise ValueError("Expected 'SUBSCRIPTION_CUSTOMER_HAS_INVOICES' for type")
    if "message" in obj:
        message = obj["message"]
        if not isinstance(message, str):
            raise ValueError("Expected str for message")
    else:
        message = None
    return SubscriptionCustomerBulkFailureCustomerHasInvoices(message)
