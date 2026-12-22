from __future__ import annotations
from typing import Any, Literal, Optional, Union

SubscriptionInvoiceSettlementMethod = Union[Literal["BANK_TRANSFER", "CARD", "OTHER"], str]
"""구독 인보이스 수동 완납 방법
"""


def _serialize_subscription_invoice_settlement_method(obj: SubscriptionInvoiceSettlementMethod) -> Any:
    if isinstance(obj, dict):
        return obj
    return obj


def _deserialize_subscription_invoice_settlement_method(obj: Any) -> SubscriptionInvoiceSettlementMethod:
    return obj
