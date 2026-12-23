from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ...common.currency import Currency, _deserialize_currency, _serialize_currency
from ...common.subscription_discount_type import SubscriptionDiscountType, _deserialize_subscription_discount_type, _serialize_subscription_discount_type

@dataclass
class CreateSubscriptionDiscountBody:
    """구독 할인 생성 입력 정보
    """
    name: str
    """할인명
    """
    type: SubscriptionDiscountType
    """할인 유형
    """
    value: int
    """할인 값

    정률은 1~100, 정액은 금액입니다.
    (int64)
    """
    store_id: Optional[str] = field(default=None)
    """상점 아이디

    접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
    """
    id: Optional[str] = field(default=None)
    """할인 아이디

    미입력 시 자동 생성됩니다.
    """
    currency: Optional[Currency] = field(default=None)
    """통화

    정액 할인에만 입력합니다. KRW, USD, JPY만 지원합니다.
    """
    redeem_by: Optional[str] = field(default=None)
    """적용 마감일

    날짜를 나타내는 문자열로, `yyyy-MM-dd` 형식을 따릅니다.
    (yyyy-MM-dd)
    """


def _serialize_create_subscription_discount_body(obj: CreateSubscriptionDiscountBody) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["name"] = obj.name
    entity["type"] = _serialize_subscription_discount_type(obj.type)
    entity["value"] = obj.value
    if obj.store_id is not None:
        entity["storeId"] = obj.store_id
    if obj.id is not None:
        entity["id"] = obj.id
    if obj.currency is not None:
        entity["currency"] = _serialize_currency(obj.currency)
    if obj.redeem_by is not None:
        entity["redeemBy"] = obj.redeem_by
    return entity


def _deserialize_create_subscription_discount_body(obj: Any) -> CreateSubscriptionDiscountBody:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "name" not in obj:
        raise KeyError("Missing required field 'name'")
    name = obj["name"]
    if not isinstance(name, str):
        raise ValueError("Expected str for name")
    if "type" not in obj:
        raise KeyError("Missing required field 'type'")
    type = obj["type"]
    type = _deserialize_subscription_discount_type(type)
    if "value" not in obj:
        raise KeyError("Missing required field 'value'")
    value = obj["value"]
    if not isinstance(value, int):
        raise ValueError("Expected int for value")
    if "storeId" in obj:
        store_id = obj["storeId"]
        if not isinstance(store_id, str):
            raise ValueError("Expected str for store_id")
    else:
        store_id = None
    if "id" in obj:
        id = obj["id"]
        if not isinstance(id, str):
            raise ValueError("Expected str for id")
    else:
        id = None
    if "currency" in obj:
        currency = obj["currency"]
        currency = _deserialize_currency(currency)
    else:
        currency = None
    if "redeemBy" in obj:
        redeem_by = obj["redeemBy"]
        if not isinstance(redeem_by, str):
            raise ValueError("Expected str for redeem_by")
    else:
        redeem_by = None
    return CreateSubscriptionDiscountBody(name, type, value, store_id, id, currency, redeem_by)
