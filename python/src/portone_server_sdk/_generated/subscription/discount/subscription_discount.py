from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ...common.currency import Currency, _deserialize_currency, _serialize_currency
from ...common.subscription_discount_type import SubscriptionDiscountType, _deserialize_subscription_discount_type, _serialize_subscription_discount_type

@dataclass
class SubscriptionDiscount:
    """구독 할인

    얼마를 깎는지만 정합니다. 무엇에 몇 회차 적용할지는 구독에 붙일 때 정합니다.
    """
    id: str
    """할인 아이디

    고객사가 직접 부여하거나 미입력 시 자동 생성됩니다.
    """
    name: str
    """할인명

    인보이스와 화면에 표시됩니다.
    """
    type: SubscriptionDiscountType
    """할인 유형
    """
    value: int
    """할인 값

    정률은 1~100, 정액은 금액입니다.
    (int64)
    """
    archived: bool
    """보관 여부

    보관된 할인은 새로 붙일 수 없고, 이미 붙은 구독에서는 잔여 회차까지 적용됩니다.
    """
    created_at: str
    """생성 시각
    (RFC 3339 date-time)
    """
    updated_at: str
    """수정 시각
    (RFC 3339 date-time)
    """
    currency: Optional[Currency] = field(default=None)
    """통화

    정액 할인에만 존재합니다.
    """
    redeem_by: Optional[str] = field(default=None)
    """적용 마감일

    이 날이 지나면 구독에 새로 붙일 수 없습니다.
    (yyyy-MM-dd)
    """


def _serialize_subscription_discount(obj: SubscriptionDiscount) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["id"] = obj.id
    entity["name"] = obj.name
    entity["type"] = _serialize_subscription_discount_type(obj.type)
    entity["value"] = obj.value
    entity["archived"] = obj.archived
    entity["createdAt"] = obj.created_at
    entity["updatedAt"] = obj.updated_at
    if obj.currency is not None:
        entity["currency"] = _serialize_currency(obj.currency)
    if obj.redeem_by is not None:
        entity["redeemBy"] = obj.redeem_by
    return entity


def _deserialize_subscription_discount(obj: Any) -> SubscriptionDiscount:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "id" not in obj:
        raise KeyError("Missing required field 'id'")
    id = obj["id"]
    if not isinstance(id, str):
        raise ValueError("Expected str for id")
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
    if "archived" not in obj:
        raise KeyError("Missing required field 'archived'")
    archived = obj["archived"]
    if not isinstance(archived, bool):
        raise ValueError("Expected bool for archived")
    if "createdAt" not in obj:
        raise KeyError("Missing required field 'createdAt'")
    created_at = obj["createdAt"]
    if not isinstance(created_at, str):
        raise ValueError("Expected str for created_at")
    if "updatedAt" not in obj:
        raise KeyError("Missing required field 'updatedAt'")
    updated_at = obj["updatedAt"]
    if not isinstance(updated_at, str):
        raise ValueError("Expected str for updated_at")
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
    return SubscriptionDiscount(id, name, type, value, archived, created_at, updated_at, currency, redeem_by)
