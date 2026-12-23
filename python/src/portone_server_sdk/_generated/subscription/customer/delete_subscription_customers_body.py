from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ...subscription.customer.subscription_customer_delete_reason import SubscriptionCustomerDeleteReason, _deserialize_subscription_customer_delete_reason, _serialize_subscription_customer_delete_reason

@dataclass
class DeleteSubscriptionCustomersBody:
    """구독 고객 일괄 삭제 입력 정보
    """
    customer_ids: list[str]
    """고객 아이디 리스트

    최대 100건이며 겹치면 안 됩니다.
    """
    reason: SubscriptionCustomerDeleteReason
    """삭제 사유

    고른 고객 모두에 똑같이 기록합니다.
    """
    store_id: Optional[str] = field(default=None)
    """상점 아이디

    접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
    """
    reason_detail: Optional[str] = field(default=None)
    """상세 사유

    삭제 사유가 기타일 때만 입력할 수 있으며 500자까지입니다. 저장하지 않고 빌링키 해지 사유로 결제사에만 전달합니다.
    """


def _serialize_delete_subscription_customers_body(obj: DeleteSubscriptionCustomersBody) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["customerIds"] = obj.customer_ids
    entity["reason"] = _serialize_subscription_customer_delete_reason(obj.reason)
    if obj.store_id is not None:
        entity["storeId"] = obj.store_id
    if obj.reason_detail is not None:
        entity["reasonDetail"] = obj.reason_detail
    return entity


def _deserialize_delete_subscription_customers_body(obj: Any) -> DeleteSubscriptionCustomersBody:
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
    if "reason" not in obj:
        raise KeyError("Missing required field 'reason'")
    reason = obj["reason"]
    reason = _deserialize_subscription_customer_delete_reason(reason)
    if "storeId" in obj:
        store_id = obj["storeId"]
        if not isinstance(store_id, str):
            raise ValueError("Expected str for store_id")
    else:
        store_id = None
    if "reasonDetail" in obj:
        reason_detail = obj["reasonDetail"]
        if not isinstance(reason_detail, str):
            raise ValueError("Expected str for reason_detail")
    else:
        reason_detail = None
    return DeleteSubscriptionCustomersBody(customer_ids, reason, store_id, reason_detail)
