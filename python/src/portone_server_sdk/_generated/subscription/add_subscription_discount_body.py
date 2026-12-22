from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ..common.subscription_discount_applies_to import SubscriptionDiscountAppliesTo, _deserialize_subscription_discount_applies_to, _serialize_subscription_discount_applies_to
from ..common.subscription_discount_duration import SubscriptionDiscountDuration, _deserialize_subscription_discount_duration, _serialize_subscription_discount_duration

@dataclass
class AddSubscriptionDiscountBody:
    """구독 할인 추가 입력 정보
    """
    discount_id: str
    """붙일 할인 아이디
    """
    applies_to: SubscriptionDiscountAppliesTo
    """적용 범위

    같은 할인을 상품 범위로 여러 번 붙일 수 있으나 상품이 겹치면 안 되고, 구독 전체 범위는 하나만 둘 수 있습니다.
    """
    duration: SubscriptionDiscountDuration
    """지속 방식
    """
    store_id: Optional[str] = field(default=None)
    """상점 아이디

    접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
    """


def _serialize_add_subscription_discount_body(obj: AddSubscriptionDiscountBody) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["discountId"] = obj.discount_id
    entity["appliesTo"] = _serialize_subscription_discount_applies_to(obj.applies_to)
    entity["duration"] = _serialize_subscription_discount_duration(obj.duration)
    if obj.store_id is not None:
        entity["storeId"] = obj.store_id
    return entity


def _deserialize_add_subscription_discount_body(obj: Any) -> AddSubscriptionDiscountBody:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "discountId" not in obj:
        raise KeyError("Missing required field 'discountId'")
    discount_id = obj["discountId"]
    if not isinstance(discount_id, str):
        raise ValueError("Expected str for discount_id")
    if "appliesTo" not in obj:
        raise KeyError("Missing required field 'appliesTo'")
    applies_to = obj["appliesTo"]
    applies_to = _deserialize_subscription_discount_applies_to(applies_to)
    if "duration" not in obj:
        raise KeyError("Missing required field 'duration'")
    duration = obj["duration"]
    duration = _deserialize_subscription_discount_duration(duration)
    if "storeId" in obj:
        store_id = obj["storeId"]
        if not isinstance(store_id, str):
            raise ValueError("Expected str for store_id")
    else:
        store_id = None
    return AddSubscriptionDiscountBody(discount_id, applies_to, duration, store_id)
