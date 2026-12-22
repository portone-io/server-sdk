from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class RevokeSubscriptionCustomerPaymentMethodBody:
    """구독 고객 결제수단 해지 입력 정보
    """
    store_id: Optional[str] = field(default=None)
    """상점 아이디

    접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
    """
    reason: Optional[str] = field(default=None)
    """해지 사유

    일부 결제사가 필수로 요구하므로 채워 보내는 것을 권장합니다.
    """


def _serialize_revoke_subscription_customer_payment_method_body(obj: RevokeSubscriptionCustomerPaymentMethodBody) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    if obj.store_id is not None:
        entity["storeId"] = obj.store_id
    if obj.reason is not None:
        entity["reason"] = obj.reason
    return entity


def _deserialize_revoke_subscription_customer_payment_method_body(obj: Any) -> RevokeSubscriptionCustomerPaymentMethodBody:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "storeId" in obj:
        store_id = obj["storeId"]
        if not isinstance(store_id, str):
            raise ValueError("Expected str for store_id")
    else:
        store_id = None
    if "reason" in obj:
        reason = obj["reason"]
        if not isinstance(reason, str):
            raise ValueError("Expected str for reason")
    else:
        reason = None
    return RevokeSubscriptionCustomerPaymentMethodBody(store_id, reason)
