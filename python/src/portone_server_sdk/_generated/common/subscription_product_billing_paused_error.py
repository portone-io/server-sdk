from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class SubscriptionProductBillingPausedError:
    """구독 상품의 청구가 중지된 경우
    """
    product_ids: list[str]
    """청구가 중지된 상품 아이디
    """
    message: Optional[str] = field(default=None)


def _serialize_subscription_product_billing_paused_error(obj: SubscriptionProductBillingPausedError) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["type"] = "SUBSCRIPTION_PRODUCT_BILLING_PAUSED"
    entity["productIds"] = obj.product_ids
    if obj.message is not None:
        entity["message"] = obj.message
    return entity


def _deserialize_subscription_product_billing_paused_error(obj: Any) -> SubscriptionProductBillingPausedError:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "type" not in obj:
        raise KeyError("Missing required field 'type'")
    type = obj["type"]
    if type != "SUBSCRIPTION_PRODUCT_BILLING_PAUSED":
        raise ValueError("Expected 'SUBSCRIPTION_PRODUCT_BILLING_PAUSED' for type")
    if "productIds" not in obj:
        raise KeyError("Missing required field 'productIds'")
    product_ids = obj["productIds"]
    if not isinstance(product_ids, list):
        raise ValueError("Expected list for product_ids")
    for i, item in enumerate(product_ids):
        if not isinstance(item, str):
            raise ValueError("Expected str for item")
    if "message" in obj:
        message = obj["message"]
        if not isinstance(message, str):
            raise ValueError("Expected str for message")
    else:
        message = None
    return SubscriptionProductBillingPausedError(product_ids, message)
