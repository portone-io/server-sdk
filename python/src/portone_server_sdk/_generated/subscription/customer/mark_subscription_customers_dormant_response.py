from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field
from ...subscription.customer.subscription_customer_bulk_item import SubscriptionCustomerBulkItem, _deserialize_subscription_customer_bulk_item, _serialize_subscription_customer_bulk_item

@dataclass
class MarkSubscriptionCustomersDormantResponse:
    """구독 고객 일괄 휴면 전환 성공 응답
    """
    items: list[SubscriptionCustomerBulkItem]
    """건별 결과

    요청한 순서대로입니다.
    """


def _serialize_mark_subscription_customers_dormant_response(obj: MarkSubscriptionCustomersDormantResponse) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["items"] = list(map(_serialize_subscription_customer_bulk_item, obj.items))
    return entity


def _deserialize_mark_subscription_customers_dormant_response(obj: Any) -> MarkSubscriptionCustomersDormantResponse:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "items" not in obj:
        raise KeyError("Missing required field 'items'")
    items = obj["items"]
    if not isinstance(items, list):
        raise ValueError("Expected list for items")
    for i, item in enumerate(items):
        item = _deserialize_subscription_customer_bulk_item(item)
        items[i] = item
    return MarkSubscriptionCustomersDormantResponse(items)
