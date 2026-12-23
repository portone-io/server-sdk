from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ...common.page_input import PageInput, _deserialize_page_input, _serialize_page_input

@dataclass
class GetSubscriptionCustomerInvoicesBody:
    """고객의 인보이스 다건 조회 입력 정보
    """
    page: PageInput
    """페이지 정보
    """
    store_id: Optional[str] = field(default=None)
    """상점 아이디

    접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
    """
    from_: Optional[str] = field(default=None)
    """조회 시작 일시

    청구 일시 기준입니다. 미입력 시 90일 전입니다.
    (RFC 3339 date-time)
    """
    to: Optional[str] = field(default=None)
    """조회 종료 일시

    청구 일시 기준입니다. 미입력 시 현재입니다.
    (RFC 3339 date-time)
    """


def _serialize_get_subscription_customer_invoices_body(obj: GetSubscriptionCustomerInvoicesBody) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["page"] = _serialize_page_input(obj.page)
    if obj.store_id is not None:
        entity["storeId"] = obj.store_id
    if obj.from_ is not None:
        entity["from"] = obj.from_
    if obj.to is not None:
        entity["to"] = obj.to
    return entity


def _deserialize_get_subscription_customer_invoices_body(obj: Any) -> GetSubscriptionCustomerInvoicesBody:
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
    if "from" in obj:
        from_ = obj["from"]
        if not isinstance(from_, str):
            raise ValueError("Expected str for from_")
    else:
        from_ = None
    if "to" in obj:
        to = obj["to"]
        if not isinstance(to, str):
            raise ValueError("Expected str for to")
    else:
        to = None
    return GetSubscriptionCustomerInvoicesBody(page, store_id, from_, to)
