from __future__ import annotations
from typing import Any, Literal, Optional, Union

SubscriptionLatestInvoiceStatusFilter = Union[Literal["PENDING", "PAID", "FAILED", "CANCELED", "PAID_MANUALLY", "NONE"], str]
"""구독의 마지막 인보이스 상태 조건

마지막 인보이스는 구독 등록을 기다리는 인보이스를 뺀 인보이스 중 청구 일시가 가장 늦은 것입니다. 기간 제한 없이 모든 인보이스에서 고릅니다.
"""


def _serialize_subscription_latest_invoice_status_filter(obj: SubscriptionLatestInvoiceStatusFilter) -> Any:
    if isinstance(obj, dict):
        return obj
    return obj


def _deserialize_subscription_latest_invoice_status_filter(obj: Any) -> SubscriptionLatestInvoiceStatusFilter:
    return obj
