from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ...common.map_string import Map_String, _deserialize_map_string, _serialize_map_string

@dataclass
class UpdateSubscriptionCustomerBody:
    """구독 고객 정보 수정 입력 정보

    입력한 필드만 고칩니다. 생성할 때 필수인 필드는 null을 보내도 무시됩니다.
    """
    store_id: Optional[str] = field(default=None)
    """상점 아이디

    접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
    """
    name: Optional[str] = field(default=None)
    """고객명

    null을 보내도 무시됩니다.
    """
    email: Optional[str] = field(default=None)
    """이메일

    변경은 다음 인보이스 메일부터 반영됩니다. null을 보내면 지웁니다.
    """
    phone_number: Optional[str] = field(default=None)
    """휴대폰 번호

    null을 보내면 지웁니다.
    """
    business_registration_number: Optional[str] = field(default=None)
    """사업자등록번호

    null을 보내면 지웁니다.
    """
    metadata: Optional[Map_String] = field(default=None)
    """사용자 정의 데이터

    입력한 값으로 전체를 교체합니다. null을 보내도 무시됩니다.
    """
    memo: Optional[str] = field(default=None)
    """메모

    고객사 내부 메모입니다. null을 보내면 지웁니다.
    """


def _serialize_update_subscription_customer_body(obj: UpdateSubscriptionCustomerBody) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    if obj.store_id is not None:
        entity["storeId"] = obj.store_id
    if obj.name is not None:
        entity["name"] = obj.name
    if obj.email is not None:
        entity["email"] = obj.email
    if obj.phone_number is not None:
        entity["phoneNumber"] = obj.phone_number
    if obj.business_registration_number is not None:
        entity["businessRegistrationNumber"] = obj.business_registration_number
    if obj.metadata is not None:
        entity["metadata"] = _serialize_map_string(obj.metadata)
    if obj.memo is not None:
        entity["memo"] = obj.memo
    return entity


def _deserialize_update_subscription_customer_body(obj: Any) -> UpdateSubscriptionCustomerBody:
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
    if "email" in obj:
        email = obj["email"]
        if not isinstance(email, str):
            raise ValueError("Expected str for email")
    else:
        email = None
    if "phoneNumber" in obj:
        phone_number = obj["phoneNumber"]
        if not isinstance(phone_number, str):
            raise ValueError("Expected str for phone_number")
    else:
        phone_number = None
    if "businessRegistrationNumber" in obj:
        business_registration_number = obj["businessRegistrationNumber"]
        if not isinstance(business_registration_number, str):
            raise ValueError("Expected str for business_registration_number")
    else:
        business_registration_number = None
    if "metadata" in obj:
        metadata = obj["metadata"]
        metadata = _deserialize_map_string(metadata)
    else:
        metadata = None
    if "memo" in obj:
        memo = obj["memo"]
        if not isinstance(memo, str):
            raise ValueError("Expected str for memo")
    else:
        memo = None
    return UpdateSubscriptionCustomerBody(store_id, name, email, phone_number, business_registration_number, metadata, memo)
