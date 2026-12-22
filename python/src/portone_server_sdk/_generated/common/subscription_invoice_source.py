from __future__ import annotations
from typing import Any, Literal, Optional, Union

SubscriptionInvoiceSource = Union[Literal["AUTO", "MANUAL"], str]
"""구독 인보이스 생성 경로
"""


def _serialize_subscription_invoice_source(obj: SubscriptionInvoiceSource) -> Any:
    if isinstance(obj, dict):
        return obj
    return obj


def _deserialize_subscription_invoice_source(obj: Any) -> SubscriptionInvoiceSource:
    return obj
