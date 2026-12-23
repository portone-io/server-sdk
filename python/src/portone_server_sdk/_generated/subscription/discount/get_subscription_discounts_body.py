from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ...common.page_input import PageInput, _deserialize_page_input, _serialize_page_input

@dataclass
class GetSubscriptionDiscountsBody:
    """구독 할인 다건 조회 입력 정보
    """
    page: PageInput
    """페이지 정보
    """
    store_id: Optional[str] = field(default=None)
    """상점 아이디

    접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
    """
    archived: Optional[bool] = field(default=None)
    """보관한 할인 포함 여부

    미입력이거나 true면 보관한 할인도 포함해 조회하고, false면 보관하지 않은 할인만 조회합니다.
    """


def _serialize_get_subscription_discounts_body(obj: GetSubscriptionDiscountsBody) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["page"] = _serialize_page_input(obj.page)
    if obj.store_id is not None:
        entity["storeId"] = obj.store_id
    if obj.archived is not None:
        entity["archived"] = obj.archived
    return entity


def _deserialize_get_subscription_discounts_body(obj: Any) -> GetSubscriptionDiscountsBody:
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
    if "archived" in obj:
        archived = obj["archived"]
        if not isinstance(archived, bool):
            raise ValueError("Expected bool for archived")
    else:
        archived = None
    return GetSubscriptionDiscountsBody(page, store_id, archived)
