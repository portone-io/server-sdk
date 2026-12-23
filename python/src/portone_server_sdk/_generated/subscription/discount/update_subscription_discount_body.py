from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class UpdateSubscriptionDiscountBody:
    """구독 할인 수정 입력 정보

    입력한 필드만 고칩니다. 생성할 때 필수인 필드는 null을 보내도 무시됩니다.
    """
    store_id: Optional[str] = field(default=None)
    """상점 아이디

    접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
    """
    name: Optional[str] = field(default=None)
    """할인명
    """


def _serialize_update_subscription_discount_body(obj: UpdateSubscriptionDiscountBody) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    if obj.store_id is not None:
        entity["storeId"] = obj.store_id
    if obj.name is not None:
        entity["name"] = obj.name
    return entity


def _deserialize_update_subscription_discount_body(obj: Any) -> UpdateSubscriptionDiscountBody:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "storeId" in obj:
        store_id = obj["storeId"]
        if not isinstance(store_id, str):
            raise ValueError("Expected str for store_id")
    else:
        store_id = None
    if "name" in obj:
        name = obj["name"]
        if not isinstance(name, str):
            raise ValueError("Expected str for name")
    else:
        name = None
    return UpdateSubscriptionDiscountBody(store_id, name)
