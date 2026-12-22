from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field
from ..common.page_info import PageInfo, _deserialize_page_info, _serialize_page_info
from ..common.subscription import Subscription, _deserialize_subscription, _serialize_subscription

@dataclass
class GetSubscriptionsResponse:
    """구독 다건 조회 성공 응답
    """
    items: list[Subscription]
    """조회된 구독 리스트
    """
    page: PageInfo
    """페이지 정보
    """


def _serialize_get_subscriptions_response(obj: GetSubscriptionsResponse) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["items"] = list(map(_serialize_subscription, obj.items))
    entity["page"] = _serialize_page_info(obj.page)
    return entity


def _deserialize_get_subscriptions_response(obj: Any) -> GetSubscriptionsResponse:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "items" not in obj:
        raise KeyError("Missing required field 'items'")
    items = obj["items"]
    if not isinstance(items, list):
        raise ValueError("Expected list for items")
    for i, item in enumerate(items):
        item = _deserialize_subscription(item)
        items[i] = item
    if "page" not in obj:
        raise KeyError("Missing required field 'page'")
    page = obj["page"]
    page = _deserialize_page_info(page)
    return GetSubscriptionsResponse(items, page)
