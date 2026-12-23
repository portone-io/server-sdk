from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class MarkSubscriptionCustomersDormantBody:
    """구독 고객 일괄 휴면 전환 입력 정보
    """
    customer_ids: list[str]
    """고객 아이디 리스트

    최대 100건이며 겹치면 안 됩니다.
    """
    store_id: Optional[str] = field(default=None)
    """상점 아이디

    접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
    """


def _serialize_mark_subscription_customers_dormant_body(obj: MarkSubscriptionCustomersDormantBody) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["customerIds"] = obj.customer_ids
    if obj.store_id is not None:
        entity["storeId"] = obj.store_id
    return entity


def _deserialize_mark_subscription_customers_dormant_body(obj: Any) -> MarkSubscriptionCustomersDormantBody:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "customerIds" not in obj:
        raise KeyError("Missing required field 'customerIds'")
    customer_ids = obj["customerIds"]
    if not isinstance(customer_ids, list):
        raise ValueError("Expected list for customer_ids")
    for i, item in enumerate(customer_ids):
        if not isinstance(item, str):
            raise ValueError("Expected str for item")
    if "storeId" in obj:
        store_id = obj["storeId"]
        if not isinstance(store_id, str):
            raise ValueError("Expected str for store_id")
    else:
        store_id = None
    return MarkSubscriptionCustomersDormantBody(customer_ids, store_id)
