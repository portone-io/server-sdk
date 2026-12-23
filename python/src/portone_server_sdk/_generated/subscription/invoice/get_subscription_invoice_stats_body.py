from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ...subscription.invoice.subscription_invoice_filter_input import SubscriptionInvoiceFilterInput, _deserialize_subscription_invoice_filter_input, _serialize_subscription_invoice_filter_input

@dataclass
class GetSubscriptionInvoiceStatsBody:
    """구독 인보이스 집계 조회 입력 정보
    """
    store_id: Optional[str] = field(default=None)
    """상점 아이디

    접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
    """
    filter: Optional[SubscriptionInvoiceFilterInput] = field(default=None)
    """조회 조건
    """


def _serialize_get_subscription_invoice_stats_body(obj: GetSubscriptionInvoiceStatsBody) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    if obj.store_id is not None:
        entity["storeId"] = obj.store_id
    if obj.filter is not None:
        entity["filter"] = _serialize_subscription_invoice_filter_input(obj.filter)
    return entity


def _deserialize_get_subscription_invoice_stats_body(obj: Any) -> GetSubscriptionInvoiceStatsBody:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "storeId" in obj:
        store_id = obj["storeId"]
        if not isinstance(store_id, str):
            raise ValueError("Expected str for store_id")
    else:
        store_id = None
    if "filter" in obj:
        filter = obj["filter"]
        filter = _deserialize_subscription_invoice_filter_input(filter)
    else:
        filter = None
    return GetSubscriptionInvoiceStatsBody(store_id, filter)
