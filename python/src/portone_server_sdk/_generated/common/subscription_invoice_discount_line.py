from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field
from ..common.subscription_discount_type import SubscriptionDiscountType, _deserialize_subscription_discount_type, _serialize_subscription_discount_type

@dataclass
class SubscriptionInvoiceDiscountLine:
    """구독 인보이스 할인 내역

    인보이스 발행 시점의 할인 조건을 그대로 담습니다. 원본 할인이 이후에 바뀌어도 변하지 않습니다.
    """
    discount_id: str
    """할인 아이디
    """
    name: str
    """할인명
    """
    type: SubscriptionDiscountType
    """할인 유형
    """
    value: int
    """할인 값
    (int64)
    """
    product_ids: list[str]
    """적용 대상 상품 아이디

    인보이스 전체에 적용된 할인이면 비어 있습니다.
    """
    discount_amount: int
    """실제 깎인 금액
    (int64)
    """


def _serialize_subscription_invoice_discount_line(obj: SubscriptionInvoiceDiscountLine) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["discountId"] = obj.discount_id
    entity["name"] = obj.name
    entity["type"] = _serialize_subscription_discount_type(obj.type)
    entity["value"] = obj.value
    entity["productIds"] = obj.product_ids
    entity["discountAmount"] = obj.discount_amount
    return entity


def _deserialize_subscription_invoice_discount_line(obj: Any) -> SubscriptionInvoiceDiscountLine:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "discountId" not in obj:
        raise KeyError("Missing required field 'discountId'")
    discount_id = obj["discountId"]
    if not isinstance(discount_id, str):
        raise ValueError("Expected str for discount_id")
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
    if "productIds" not in obj:
        raise KeyError("Missing required field 'productIds'")
    product_ids = obj["productIds"]
    if not isinstance(product_ids, list):
        raise ValueError("Expected list for product_ids")
    for i, item in enumerate(product_ids):
        if not isinstance(item, str):
            raise ValueError("Expected str for item")
    if "discountAmount" not in obj:
        raise KeyError("Missing required field 'discountAmount'")
    discount_amount = obj["discountAmount"]
    if not isinstance(discount_amount, int):
        raise ValueError("Expected int for discount_amount")
    return SubscriptionInvoiceDiscountLine(discount_id, name, type, value, product_ids, discount_amount)
