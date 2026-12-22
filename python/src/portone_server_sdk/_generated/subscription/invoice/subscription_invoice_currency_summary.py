from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field
from ...common.currency import Currency, _deserialize_currency, _serialize_currency

@dataclass
class SubscriptionInvoiceCurrencySummary:
    """구독 인보이스 통화별 집계
    """
    currency: Currency
    """통화
    """
    count: int
    """건수
    (int64)
    """
    total_amount: int
    """청구 총액 합
    (int64)
    """
    paid_amount: int
    """결제 금액 합

    결제 완료·수동 완납 인보이스의 금액 합입니다.
    (int64)
    """


def _serialize_subscription_invoice_currency_summary(obj: SubscriptionInvoiceCurrencySummary) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["currency"] = _serialize_currency(obj.currency)
    entity["count"] = obj.count
    entity["totalAmount"] = obj.total_amount
    entity["paidAmount"] = obj.paid_amount
    return entity


def _deserialize_subscription_invoice_currency_summary(obj: Any) -> SubscriptionInvoiceCurrencySummary:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "currency" not in obj:
        raise KeyError("Missing required field 'currency'")
    currency = obj["currency"]
    currency = _deserialize_currency(currency)
    if "count" not in obj:
        raise KeyError("Missing required field 'count'")
    count = obj["count"]
    if not isinstance(count, int):
        raise ValueError("Expected int for count")
    if "totalAmount" not in obj:
        raise KeyError("Missing required field 'totalAmount'")
    total_amount = obj["totalAmount"]
    if not isinstance(total_amount, int):
        raise ValueError("Expected int for total_amount")
    if "paidAmount" not in obj:
        raise KeyError("Missing required field 'paidAmount'")
    paid_amount = obj["paidAmount"]
    if not isinstance(paid_amount, int):
        raise ValueError("Expected int for paid_amount")
    return SubscriptionInvoiceCurrencySummary(currency, count, total_amount, paid_amount)
