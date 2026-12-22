from __future__ import annotations
from typing import Any, Literal, Optional, Union

SubscriptionInvoiceEmailLocale = Union[Literal["KO_KR", "EN_US", "JA_JP"], str]
"""인보이스 메일 언어
"""


def _serialize_subscription_invoice_email_locale(obj: SubscriptionInvoiceEmailLocale) -> Any:
    if isinstance(obj, dict):
        return obj
    return obj


def _deserialize_subscription_invoice_email_locale(obj: Any) -> SubscriptionInvoiceEmailLocale:
    return obj
