from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field
from ..common.currency import Currency, _deserialize_currency, _serialize_currency
from ..common.subscription_invoice_discount_line import SubscriptionInvoiceDiscountLine, _deserialize_subscription_invoice_discount_line, _serialize_subscription_invoice_discount_line
from ..common.subscription_invoice_item import SubscriptionInvoiceItem, _deserialize_subscription_invoice_item, _serialize_subscription_invoice_item

@dataclass
class SubscriptionInvoicePreview:
    """다음 인보이스 미리보기 결과
    """
    billing_at: str
    """청구 예정 일시
    (RFC 3339 date-time)
    """
    sequence: int
    """청구 회차
    (int32)
    """
    items: list[SubscriptionInvoiceItem]
    """청구 항목
    """
    discounts: list[SubscriptionInvoiceDiscountLine]
    """적용될 할인 내역
    """
    currency: Currency
    """통화
    """
    supply_amount: int
    """공급가액
    (int64)
    """
    vat_amount: int
    """부가세
    (int64)
    """
    tax_free_amount: int
    """면세 금액

    청구 총액 중 면세 금액입니다. 면세 상품이 없으면 0입니다.
    (int64)
    """
    total_amount: int
    """청구 총액
    (int64)
    """


def _serialize_subscription_invoice_preview(obj: SubscriptionInvoicePreview) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["billingAt"] = obj.billing_at
    entity["sequence"] = obj.sequence
    entity["items"] = list(map(_serialize_subscription_invoice_item, obj.items))
    entity["discounts"] = list(map(_serialize_subscription_invoice_discount_line, obj.discounts))
    entity["currency"] = _serialize_currency(obj.currency)
    entity["supplyAmount"] = obj.supply_amount
    entity["vatAmount"] = obj.vat_amount
    entity["taxFreeAmount"] = obj.tax_free_amount
    entity["totalAmount"] = obj.total_amount
    return entity


def _deserialize_subscription_invoice_preview(obj: Any) -> SubscriptionInvoicePreview:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "billingAt" not in obj:
        raise KeyError("Missing required field 'billingAt'")
    billing_at = obj["billingAt"]
    if not isinstance(billing_at, str):
        raise ValueError("Expected str for billing_at")
    if "sequence" not in obj:
        raise KeyError("Missing required field 'sequence'")
    sequence = obj["sequence"]
    if not isinstance(sequence, int):
        raise ValueError("Expected int for sequence")
    if "items" not in obj:
        raise KeyError("Missing required field 'items'")
    items = obj["items"]
    if not isinstance(items, list):
        raise ValueError("Expected list for items")
    for i, item in enumerate(items):
        item = _deserialize_subscription_invoice_item(item)
        items[i] = item
    if "discounts" not in obj:
        raise KeyError("Missing required field 'discounts'")
    discounts = obj["discounts"]
    if not isinstance(discounts, list):
        raise ValueError("Expected list for discounts")
    for i, item in enumerate(discounts):
        item = _deserialize_subscription_invoice_discount_line(item)
        discounts[i] = item
    if "currency" not in obj:
        raise KeyError("Missing required field 'currency'")
    currency = obj["currency"]
    currency = _deserialize_currency(currency)
    if "supplyAmount" not in obj:
        raise KeyError("Missing required field 'supplyAmount'")
    supply_amount = obj["supplyAmount"]
    if not isinstance(supply_amount, int):
        raise ValueError("Expected int for supply_amount")
    if "vatAmount" not in obj:
        raise KeyError("Missing required field 'vatAmount'")
    vat_amount = obj["vatAmount"]
    if not isinstance(vat_amount, int):
        raise ValueError("Expected int for vat_amount")
    if "taxFreeAmount" not in obj:
        raise KeyError("Missing required field 'taxFreeAmount'")
    tax_free_amount = obj["taxFreeAmount"]
    if not isinstance(tax_free_amount, int):
        raise ValueError("Expected int for tax_free_amount")
    if "totalAmount" not in obj:
        raise KeyError("Missing required field 'totalAmount'")
    total_amount = obj["totalAmount"]
    if not isinstance(total_amount, int):
        raise ValueError("Expected int for total_amount")
    return SubscriptionInvoicePreview(billing_at, sequence, items, discounts, currency, supply_amount, vat_amount, tax_free_amount, total_amount)
