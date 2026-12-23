from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ...common.map_string import Map_String, _deserialize_map_string, _serialize_map_string
from ...subscription.customer.subscription_customer_create_subscription_input import SubscriptionCustomerCreateSubscriptionInput, _deserialize_subscription_customer_create_subscription_input, _serialize_subscription_customer_create_subscription_input

@dataclass
class CreateSubscriptionCustomerBody:
    """구독 고객 등록 입력 정보
    """
    store_id: Optional[str] = field(default=None)
    """상점 아이디

    접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
    """
    id: Optional[str] = field(default=None)
    """고객 아이디

    미입력 시 새 고객으로 등록하고 아이디를 자동 생성합니다. 입력한 아이디의 고객이 있으면 그 고객을 갱신하고, createOnly가 true면 갱신하지 않고 실패합니다.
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
    billing_key: Optional[str] = field(default=None)
    """등록할 빌링키

    해당 상점에서 발급된 카드·페이팔·간편결제 빌링키여야 합니다. 미입력 시 결제수단 없이 고객만 등록하며, 기존 고객이면 빌링키를 바꾸지 않습니다. 구독을 함께 만들려면 필수입니다.
    """
    metadata: Optional[Map_String] = field(default=None)
    """사용자 정의 데이터

    입력한 값으로 전체를 교체합니다.
    """
    memo: Optional[str] = field(default=None)
    """메모

    고객사 내부 메모입니다.
    """
    subscription: Optional[SubscriptionCustomerCreateSubscriptionInput] = field(default=None)
    """함께 만들 구독

    입력하면 고객 등록과 구독 생성을 한 번에 처리합니다. 구독 생성이 실패하면 고객도 만들지 않습니다.
    """
    create_only: Optional[bool] = field(default=None)
    """신규 등록 전용 여부

    true면 새 고객만 등록합니다. 입력한 아이디의 고객이 이미 있으면 갱신하지 않고 실패합니다. 미입력 시 false입니다.
    """


def _serialize_create_subscription_customer_body(obj: CreateSubscriptionCustomerBody) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    if obj.store_id is not None:
        entity["storeId"] = obj.store_id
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
    if obj.billing_key is not None:
        entity["billingKey"] = obj.billing_key
    if obj.metadata is not None:
        entity["metadata"] = _serialize_map_string(obj.metadata)
    if obj.memo is not None:
        entity["memo"] = obj.memo
    if obj.subscription is not None:
        entity["subscription"] = _serialize_subscription_customer_create_subscription_input(obj.subscription)
    if obj.create_only is not None:
        entity["createOnly"] = obj.create_only
    return entity


def _deserialize_create_subscription_customer_body(obj: Any) -> CreateSubscriptionCustomerBody:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "storeId" in obj:
        store_id = obj["storeId"]
        if not isinstance(store_id, str):
            raise ValueError("Expected str for store_id")
    else:
        store_id = None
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
    if "billingKey" in obj:
        billing_key = obj["billingKey"]
        if not isinstance(billing_key, str):
            raise ValueError("Expected str for billing_key")
    else:
        billing_key = None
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
    if "subscription" in obj:
        subscription = obj["subscription"]
        subscription = _deserialize_subscription_customer_create_subscription_input(subscription)
    else:
        subscription = None
    if "createOnly" in obj:
        create_only = obj["createOnly"]
        if not isinstance(create_only, bool):
            raise ValueError("Expected bool for create_only")
    else:
        create_only = None
    return CreateSubscriptionCustomerBody(store_id, id, name, email, phone_number, business_registration_number, billing_key, metadata, memo, subscription, create_only)
