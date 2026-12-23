from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ..common.subscription_product_tax_type import SubscriptionProductTaxType, _deserialize_subscription_product_tax_type, _serialize_subscription_product_tax_type

@dataclass
class SubscriptionInvoiceItem:
    """구독 인보이스 항목
    """
    name: str
    """항목명
    """
    unit_price: int
    """단가
    (int64)
    """
    quantity: int
    """수량
    (int32)
    """
    amount: int
    """항목 금액

    단가와 수량을 곱한 금액입니다.
    (int64)
    """
    tax_type: SubscriptionProductTaxType
    """과세 구분

    인보이스 발행 시점 상품의 과세 구분입니다. 수동 청구로 추가한 임의 항목은 과세입니다.
    """
    product_id: Optional[str] = field(default=None)
    """상품 아이디

    수동 청구로 추가한 임의 항목에는 없습니다.
    """


def _serialize_subscription_invoice_item(obj: SubscriptionInvoiceItem) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["name"] = obj.name
    entity["unitPrice"] = obj.unit_price
    entity["quantity"] = obj.quantity
    entity["amount"] = obj.amount
    entity["taxType"] = _serialize_subscription_product_tax_type(obj.tax_type)
    if obj.product_id is not None:
        entity["productId"] = obj.product_id
    return entity


def _deserialize_subscription_invoice_item(obj: Any) -> SubscriptionInvoiceItem:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "name" not in obj:
        raise KeyError("Missing required field 'name'")
    name = obj["name"]
    if not isinstance(name, str):
        raise ValueError("Expected str for name")
    if "unitPrice" not in obj:
        raise KeyError("Missing required field 'unitPrice'")
    unit_price = obj["unitPrice"]
    if not isinstance(unit_price, int):
        raise ValueError("Expected int for unit_price")
    if "quantity" not in obj:
        raise KeyError("Missing required field 'quantity'")
    quantity = obj["quantity"]
    if not isinstance(quantity, int):
        raise ValueError("Expected int for quantity")
    if "amount" not in obj:
        raise KeyError("Missing required field 'amount'")
    amount = obj["amount"]
    if not isinstance(amount, int):
        raise ValueError("Expected int for amount")
    if "taxType" not in obj:
        raise KeyError("Missing required field 'taxType'")
    tax_type = obj["taxType"]
    tax_type = _deserialize_subscription_product_tax_type(tax_type)
    if "productId" in obj:
        product_id = obj["productId"]
        if not isinstance(product_id, str):
            raise ValueError("Expected str for product_id")
    else:
        product_id = None
    return SubscriptionInvoiceItem(name, unit_price, quantity, amount, tax_type, product_id)
