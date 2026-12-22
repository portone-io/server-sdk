from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ...common.map_string import Map_String, _deserialize_map_string, _serialize_map_string
from ...common.page_input import PageInput, _deserialize_page_input, _serialize_page_input
from ...subscription.customer.subscription_customer_filter_input import SubscriptionCustomerFilterInput, _deserialize_subscription_customer_filter_input, _serialize_subscription_customer_filter_input

@dataclass
class GetSubscriptionCustomersBody:
    """구독 고객 다건 조회 입력 정보
    """
    page: PageInput
    """페이지 정보
    """
    store_id: Optional[str] = field(default=None)
    """상점 아이디

    접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
    """
    metadata: Optional[Map_String] = field(default=None)
    """사용자 정의 데이터

    입력한 key-value가 모두 일치하는 고객만 조회합니다.
    """
    filter: Optional[SubscriptionCustomerFilterInput] = field(default=None)
    """조회 조건
    """


def _serialize_get_subscription_customers_body(obj: GetSubscriptionCustomersBody) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["page"] = _serialize_page_input(obj.page)
    if obj.store_id is not None:
        entity["storeId"] = obj.store_id
    if obj.metadata is not None:
        entity["metadata"] = _serialize_map_string(obj.metadata)
    if obj.filter is not None:
        entity["filter"] = _serialize_subscription_customer_filter_input(obj.filter)
    return entity


def _deserialize_get_subscription_customers_body(obj: Any) -> GetSubscriptionCustomersBody:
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
    if "metadata" in obj:
        metadata = obj["metadata"]
        metadata = _deserialize_map_string(metadata)
    else:
        metadata = None
    if "filter" in obj:
        filter = obj["filter"]
        filter = _deserialize_subscription_customer_filter_input(filter)
    else:
        filter = None
    return GetSubscriptionCustomersBody(page, store_id, metadata, filter)
