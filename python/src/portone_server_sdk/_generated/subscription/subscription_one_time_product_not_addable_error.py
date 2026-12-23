from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class SubscriptionOneTimeProductNotAddableError:
    """첫 회차를 청구한 구독에 일회성 상품을 추가하려는 경우
    """
    product_ids: list[str]
    """추가할 수 없는 일회성 상품 아이디
    """
    message: Optional[str] = field(default=None)


def _serialize_subscription_one_time_product_not_addable_error(obj: SubscriptionOneTimeProductNotAddableError) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["type"] = "SUBSCRIPTION_ONE_TIME_PRODUCT_NOT_ADDABLE"
    entity["productIds"] = obj.product_ids
    if obj.message is not None:
        entity["message"] = obj.message
    return entity


def _deserialize_subscription_one_time_product_not_addable_error(obj: Any) -> SubscriptionOneTimeProductNotAddableError:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "type" not in obj:
        raise KeyError("Missing required field 'type'")
    type = obj["type"]
    if type != "SUBSCRIPTION_ONE_TIME_PRODUCT_NOT_ADDABLE":
        raise ValueError("Expected 'SUBSCRIPTION_ONE_TIME_PRODUCT_NOT_ADDABLE' for type")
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
    return SubscriptionOneTimeProductNotAddableError(product_ids, message)
