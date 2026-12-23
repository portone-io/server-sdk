from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ..common.map_string import Map_String, _deserialize_map_string, _serialize_map_string
from ..common.subscription_customer_billing_key_method import SubscriptionCustomerBillingKeyMethod, _deserialize_subscription_customer_billing_key_method, _serialize_subscription_customer_billing_key_method
from ..common.subscription_customer_card import SubscriptionCustomerCard, _deserialize_subscription_customer_card, _serialize_subscription_customer_card
from ..common.subscription_customer_easy_pay import SubscriptionCustomerEasyPay, _deserialize_subscription_customer_easy_pay, _serialize_subscription_customer_easy_pay
from ..common.subscription_customer_status import SubscriptionCustomerStatus, _deserialize_subscription_customer_status, _serialize_subscription_customer_status

@dataclass
class SubscriptionCustomer:
    """구독 고객

    구독 결제의 대상이 되는 고객입니다. 고객당 빌링키는 하나입니다.
    """
    id: str
    """고객 아이디

    고객사가 직접 부여합니다.
    """
    name: str
    """고객명
    """
    status: SubscriptionCustomerStatus
    """고객 상태
    """
    metadata: Map_String
    """사용자 정의 데이터
    """
    created_at: str
    """생성 시각
    (RFC 3339 date-time)
    """
    updated_at: str
    """수정 시각
    (RFC 3339 date-time)
    """
    email: Optional[str] = field(default=None)
    """이메일

    결제 결과 인보이스를 받는 주소입니다.
    """
    phone_number: Optional[str] = field(default=None)
    """휴대폰 번호
    """
    business_registration_number: Optional[str] = field(default=None)
    """사업자등록번호
    """
    billing_key: Optional[str] = field(default=None)
    """현재 빌링키

    해지하면 없어집니다.
    """
    billing_key_method: Optional[SubscriptionCustomerBillingKeyMethod] = field(default=None)
    """현재 빌링키의 결제수단

    빌링키가 없으면 없습니다.
    """
    card: Optional[SubscriptionCustomerCard] = field(default=None)
    """현재 빌링키의 카드

    빌링키가 없거나 결제사가 카드 정보를 주지 않았으면 없습니다. 간편결제에 등록한 카드는 easyPay에 있습니다.
    """
    easy_pay: Optional[SubscriptionCustomerEasyPay] = field(default=None)
    """현재 빌링키의 간편결제 정보

    현재 빌링키가 간편결제일 때만 있습니다.
    """
    is_test: Optional[bool] = field(default=None)
    """테스트 여부

    테스트 채널 빌링키를 쓰는 고객이면 true입니다. 처음 등록한 빌링키로 정해지며 바뀌지 않습니다. 빌링키를 해지해도 유지되고, 빌링키를 등록한 적이 없으면 없습니다.
    """
    memo: Optional[str] = field(default=None)
    """메모

    고객사 내부 메모입니다.
    """


def _serialize_subscription_customer(obj: SubscriptionCustomer) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["id"] = obj.id
    entity["name"] = obj.name
    entity["status"] = _serialize_subscription_customer_status(obj.status)
    entity["metadata"] = _serialize_map_string(obj.metadata)
    entity["createdAt"] = obj.created_at
    entity["updatedAt"] = obj.updated_at
    if obj.email is not None:
        entity["email"] = obj.email
    if obj.phone_number is not None:
        entity["phoneNumber"] = obj.phone_number
    if obj.business_registration_number is not None:
        entity["businessRegistrationNumber"] = obj.business_registration_number
    if obj.billing_key is not None:
        entity["billingKey"] = obj.billing_key
    if obj.billing_key_method is not None:
        entity["billingKeyMethod"] = _serialize_subscription_customer_billing_key_method(obj.billing_key_method)
    if obj.card is not None:
        entity["card"] = _serialize_subscription_customer_card(obj.card)
    if obj.easy_pay is not None:
        entity["easyPay"] = _serialize_subscription_customer_easy_pay(obj.easy_pay)
    if obj.is_test is not None:
        entity["isTest"] = obj.is_test
    if obj.memo is not None:
        entity["memo"] = obj.memo
    return entity


def _deserialize_subscription_customer(obj: Any) -> SubscriptionCustomer:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "id" not in obj:
        raise KeyError("Missing required field 'id'")
    id = obj["id"]
    if not isinstance(id, str):
        raise ValueError("Expected str for id")
    if "name" not in obj:
        raise KeyError("Missing required field 'name'")
    name = obj["name"]
    if not isinstance(name, str):
        raise ValueError("Expected str for name")
    if "status" not in obj:
        raise KeyError("Missing required field 'status'")
    status = obj["status"]
    status = _deserialize_subscription_customer_status(status)
    if "metadata" not in obj:
        raise KeyError("Missing required field 'metadata'")
    metadata = obj["metadata"]
    metadata = _deserialize_map_string(metadata)
    if "createdAt" not in obj:
        raise KeyError("Missing required field 'createdAt'")
    created_at = obj["createdAt"]
    if not isinstance(created_at, str):
        raise ValueError("Expected str for created_at")
    if "updatedAt" not in obj:
        raise KeyError("Missing required field 'updatedAt'")
    updated_at = obj["updatedAt"]
    if not isinstance(updated_at, str):
        raise ValueError("Expected str for updated_at")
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
    if "billingKeyMethod" in obj:
        billing_key_method = obj["billingKeyMethod"]
        billing_key_method = _deserialize_subscription_customer_billing_key_method(billing_key_method)
    else:
        billing_key_method = None
    if "card" in obj:
        card = obj["card"]
        card = _deserialize_subscription_customer_card(card)
    else:
        card = None
    if "easyPay" in obj:
        easy_pay = obj["easyPay"]
        easy_pay = _deserialize_subscription_customer_easy_pay(easy_pay)
    else:
        easy_pay = None
    if "isTest" in obj:
        is_test = obj["isTest"]
        if not isinstance(is_test, bool):
            raise ValueError("Expected bool for is_test")
    else:
        is_test = None
    if "memo" in obj:
        memo = obj["memo"]
        if not isinstance(memo, str):
            raise ValueError("Expected str for memo")
    else:
        memo = None
    return SubscriptionCustomer(id, name, status, metadata, created_at, updated_at, email, phone_number, business_registration_number, billing_key, billing_key_method, card, easy_pay, is_test, memo)
