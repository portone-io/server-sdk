from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field
from ...common.page_info import PageInfo, _deserialize_page_info, _serialize_page_info
from ...common.subscription_invoice import SubscriptionInvoice, _deserialize_subscription_invoice, _serialize_subscription_invoice

@dataclass
class GetSubscriptionCustomerInvoicesResponse:
    """고객의 인보이스 다건 조회 성공 응답
    """
    items: list[SubscriptionInvoice]
    """조회된 인보이스 리스트
    """
    page: PageInfo
    """페이지 정보
    """


def _serialize_get_subscription_customer_invoices_response(obj: GetSubscriptionCustomerInvoicesResponse) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["items"] = list(map(_serialize_subscription_invoice, obj.items))
    entity["page"] = _serialize_page_info(obj.page)
    return entity


def _deserialize_get_subscription_customer_invoices_response(obj: Any) -> GetSubscriptionCustomerInvoicesResponse:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "items" not in obj:
        raise KeyError("Missing required field 'items'")
    items = obj["items"]
    if not isinstance(items, list):
        raise ValueError("Expected list for items")
    for i, item in enumerate(items):
        item = _deserialize_subscription_invoice(item)
        items[i] = item
    if "page" not in obj:
        raise KeyError("Missing required field 'page'")
    page = obj["page"]
    page = _deserialize_page_info(page)
    return GetSubscriptionCustomerInvoicesResponse(items, page)
