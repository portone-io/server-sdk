from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ..common.map_string import Map_String, _deserialize_map_string, _serialize_map_string

@dataclass
class SubscriptionPreRegisterCustomerInput:
    """함께 등록할 구독 고객 정보
    """
    id: Optional[str] = field(default=None)
    """고객 아이디

    미입력 시 새 고객으로 등록하고 아이디를 자동 생성합니다. 입력한 아이디의 고객이 있으면 그 고객을 갱신합니다.
    """
    name: Optional[str] = field(default=None)
    """고객명

    신규 고객이면 필수입니다.
    """
    email: Optional[str] = field(default=None)
    """이메일
    """
    phone_number: Optional[str] = field(default=None)
    """휴대폰 번호
    """
    business_registration_number: Optional[str] = field(default=None)
    """사업자등록번호
    """
    metadata: Optional[Map_String] = field(default=None)
    """사용자 정의 데이터

    입력한 값으로 전체를 교체합니다.
    """
    memo: Optional[str] = field(default=None)
    """메모

    고객사 내부 메모입니다.
    """


def _serialize_subscription_pre_register_customer_input(obj: SubscriptionPreRegisterCustomerInput) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    if obj.id is not None:
        entity["id"] = obj.id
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


def _deserialize_subscription_pre_register_customer_input(obj: Any) -> SubscriptionPreRegisterCustomerInput:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "id" in obj:
        id = obj["id"]
        if not isinstance(id, str):
            raise ValueError("Expected str for id")
    else:
        id = None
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
    return SubscriptionPreRegisterCustomerInput(id, name, email, phone_number, business_registration_number, metadata, memo)
