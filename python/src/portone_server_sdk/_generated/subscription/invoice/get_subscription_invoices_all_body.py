from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ...common.page_input import PageInput, _deserialize_page_input, _serialize_page_input
from ...common.sort_order import SortOrder, _deserialize_sort_order, _serialize_sort_order
from ...subscription.invoice.subscription_invoice_filter_input import SubscriptionInvoiceFilterInput, _deserialize_subscription_invoice_filter_input, _serialize_subscription_invoice_filter_input
from ...subscription.invoice.subscription_invoice_sort_by import SubscriptionInvoiceSortBy, _deserialize_subscription_invoice_sort_by, _serialize_subscription_invoice_sort_by
from ...common.subscription_invoice_status import SubscriptionInvoiceStatus, _deserialize_subscription_invoice_status, _serialize_subscription_invoice_status

@dataclass
class GetSubscriptionInvoicesAllBody:
    """구독 인보이스 다건 조회 입력 정보
    """
    page: PageInput
    """페이지 정보
    """
    store_id: Optional[str] = field(default=None)
    """상점 아이디

    접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
    """
    statuses: Optional[list[SubscriptionInvoiceStatus]] = field(default=None)
    """인보이스 상태 리스트

    미입력 시 모든 상태를 조회합니다.
    """
    filter: Optional[SubscriptionInvoiceFilterInput] = field(default=None)
    """조회 조건
    """
    sort_by: Optional[SubscriptionInvoiceSortBy] = field(default=None)
    """정렬 기준

    미입력 시 조회 기준 시점입니다.
    """
    sort_order: Optional[SortOrder] = field(default=None)
    """정렬 방향

    미입력 시 내림차순입니다.
    """


def _serialize_get_subscription_invoices_all_body(obj: GetSubscriptionInvoicesAllBody) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["page"] = _serialize_page_input(obj.page)
    if obj.store_id is not None:
        entity["storeId"] = obj.store_id
    if obj.statuses is not None:
        entity["statuses"] = list(map(_serialize_subscription_invoice_status, obj.statuses))
    if obj.filter is not None:
        entity["filter"] = _serialize_subscription_invoice_filter_input(obj.filter)
    if obj.sort_by is not None:
        entity["sortBy"] = _serialize_subscription_invoice_sort_by(obj.sort_by)
    if obj.sort_order is not None:
        entity["sortOrder"] = _serialize_sort_order(obj.sort_order)
    return entity


def _deserialize_get_subscription_invoices_all_body(obj: Any) -> GetSubscriptionInvoicesAllBody:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "page" not in obj:
        raise KeyError("Missing required field 'page'")
    page = obj["page"]
    page = _deserialize_page_input(page)
    if "storeId" in obj:
        store_id = obj["storeId"]
        if not isinstance(store_id, str):
            raise ValueError("Expected str for store_id")
    else:
        store_id = None
    if "statuses" in obj:
        statuses = obj["statuses"]
        if not isinstance(statuses, list):
            raise ValueError("Expected list for statuses")
        for i, item in enumerate(statuses):
            item = _deserialize_subscription_invoice_status(item)
            statuses[i] = item
    else:
        statuses = None
    if "filter" in obj:
        filter = obj["filter"]
        filter = _deserialize_subscription_invoice_filter_input(filter)
    else:
        filter = None
    if "sortBy" in obj:
        sort_by = obj["sortBy"]
        sort_by = _deserialize_subscription_invoice_sort_by(sort_by)
    else:
        sort_by = None
    if "sortOrder" in obj:
        sort_order = obj["sortOrder"]
        sort_order = _deserialize_sort_order(sort_order)
    else:
        sort_order = None
    return GetSubscriptionInvoicesAllBody(page, store_id, statuses, filter, sort_by, sort_order)
