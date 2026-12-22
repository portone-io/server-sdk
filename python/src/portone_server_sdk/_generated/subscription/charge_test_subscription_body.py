from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class ChargeTestSubscriptionBody:
    """테스트 구독 즉시 청구 입력 정보
    """
    store_id: Optional[str] = field(default=None)
    """상점 아이디

    접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
    """
    simulate_failure: Optional[bool] = field(default=None)
    """실패 시뮬레이션 여부

    true면 결제사에 요청하지 않고 결제 실패로 처리합니다. 실패 웹훅과 미완료 상태를 시험할 때 씁니다.
    """


def _serialize_charge_test_subscription_body(obj: ChargeTestSubscriptionBody) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    if obj.store_id is not None:
        entity["storeId"] = obj.store_id
    if obj.simulate_failure is not None:
        entity["simulateFailure"] = obj.simulate_failure
    return entity


def _deserialize_charge_test_subscription_body(obj: Any) -> ChargeTestSubscriptionBody:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "storeId" in obj:
        store_id = obj["storeId"]
        if not isinstance(store_id, str):
            raise ValueError("Expected str for store_id")
    else:
        store_id = None
    if "simulateFailure" in obj:
        simulate_failure = obj["simulateFailure"]
        if not isinstance(simulate_failure, bool):
            raise ValueError("Expected bool for simulate_failure")
    else:
        simulate_failure = None
    return ChargeTestSubscriptionBody(store_id, simulate_failure)
