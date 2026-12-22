from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field
from ..common.subscription import Subscription, _deserialize_subscription, _serialize_subscription
from ..common.subscription_customer import SubscriptionCustomer, _deserialize_subscription_customer, _serialize_subscription_customer

@dataclass
class PreRegisterSubscriptionResponse:
    """구독 사전 등록 성공 응답
    """
    subscription: Subscription
    """사전 등록된 구독
    """
    customer: SubscriptionCustomer
    """구독 고객
    """
    registration_secret: str
    """구독 등록 비밀값

    구독 등록 결제창을 열 때 subscriptionId와 함께 넘깁니다. 이 응답에서만 받을 수 있고 다시 조회할 수 없으니, 결제 페이지 응답 본문으로 브라우저에 전달해 주세요. URL에 넣지 마세요.
    """


def _serialize_pre_register_subscription_response(obj: PreRegisterSubscriptionResponse) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["subscription"] = _serialize_subscription(obj.subscription)
    entity["customer"] = _serialize_subscription_customer(obj.customer)
    entity["registrationSecret"] = obj.registration_secret
    return entity


def _deserialize_pre_register_subscription_response(obj: Any) -> PreRegisterSubscriptionResponse:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "subscription" not in obj:
        raise KeyError("Missing required field 'subscription'")
    subscription = obj["subscription"]
    subscription = _deserialize_subscription(subscription)
    if "customer" not in obj:
        raise KeyError("Missing required field 'customer'")
    customer = obj["customer"]
    customer = _deserialize_subscription_customer(customer)
    if "registrationSecret" not in obj:
        raise KeyError("Missing required field 'registrationSecret'")
    registration_secret = obj["registrationSecret"]
    if not isinstance(registration_secret, str):
        raise ValueError("Expected str for registration_secret")
    return PreRegisterSubscriptionResponse(subscription, customer, registration_secret)
