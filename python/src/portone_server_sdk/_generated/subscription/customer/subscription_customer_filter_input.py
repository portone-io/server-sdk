from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ...subscription.customer.subscription_customer_mode_filter import SubscriptionCustomerModeFilter, _deserialize_subscription_customer_mode_filter, _serialize_subscription_customer_mode_filter
from ...subscription.customer.subscription_customer_payment_method_filter import SubscriptionCustomerPaymentMethodFilter, _deserialize_subscription_customer_payment_method_filter, _serialize_subscription_customer_payment_method_filter
from ...common.subscription_customer_status import SubscriptionCustomerStatus, _deserialize_subscription_customer_status, _serialize_subscription_customer_status

@dataclass
class SubscriptionCustomerFilterInput:
    """구독 고객 조회 조건

    입력한 조건을 모두 만족하는 고객만 조회합니다. 삭제된 고객은 조회되지 않습니다.
    """
    created_from: Optional[str] = field(default=None)
    """등록 시작 일시

    고객 생성 시각 기준이며, 미입력 시 제한하지 않습니다.
    (RFC 3339 date-time)
    """
    created_to: Optional[str] = field(default=None)
    """등록 종료 일시

    고객 생성 시각 기준이며, 미입력 시 제한하지 않습니다.
    (RFC 3339 date-time)
    """
    id: Optional[str] = field(default=None)
    """고객 아이디

    부분 일치이며 대소문자를 구분하지 않습니다.
    """
    name: Optional[str] = field(default=None)
    """고객명

    부분 일치이며 대소문자를 구분하지 않습니다.
    """
    email: Optional[str] = field(default=None)
    """이메일

    부분 일치이며 대소문자를 구분하지 않습니다. 개인정보가 가려져 조회되는 권한으로는 사용할 수 없습니다.
    """
    phone_number: Optional[str] = field(default=None)
    """휴대폰 번호

    부분 일치이며, 하이픈 등을 뺀 숫자만 비교해도 일치하면 조회합니다. 개인정보가 가려져 조회되는 권한으로는 사용할 수 없습니다.
    """
    modes: Optional[list[SubscriptionCustomerModeFilter]] = field(default=None)
    """결제 구분 리스트

    미입력 시 모든 구분을 조회합니다. 결제 구분별 고객 수에는 이 조건이 적용되지 않습니다.
    """
    payment_methods: Optional[list[SubscriptionCustomerPaymentMethodFilter]] = field(default=None)
    """결제수단 리스트

    미입력 시 모든 결제수단을 조회합니다.
    """
    statuses: Optional[list[SubscriptionCustomerStatus]] = field(default=None)
    """고객 상태 리스트

    미입력 시 모든 상태를 조회합니다.
    """


def _serialize_subscription_customer_filter_input(obj: SubscriptionCustomerFilterInput) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    if obj.created_from is not None:
        entity["createdFrom"] = obj.created_from
    if obj.created_to is not None:
        entity["createdTo"] = obj.created_to
    if obj.id is not None:
        entity["id"] = obj.id
    if obj.name is not None:
        entity["name"] = obj.name
    if obj.email is not None:
        entity["email"] = obj.email
    if obj.phone_number is not None:
        entity["phoneNumber"] = obj.phone_number
    if obj.modes is not None:
        entity["modes"] = list(map(_serialize_subscription_customer_mode_filter, obj.modes))
    if obj.payment_methods is not None:
        entity["paymentMethods"] = list(map(_serialize_subscription_customer_payment_method_filter, obj.payment_methods))
    if obj.statuses is not None:
        entity["statuses"] = list(map(_serialize_subscription_customer_status, obj.statuses))
    return entity


def _deserialize_subscription_customer_filter_input(obj: Any) -> SubscriptionCustomerFilterInput:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "createdFrom" in obj:
        created_from = obj["createdFrom"]
        if not isinstance(created_from, str):
            raise ValueError("Expected str for created_from")
    else:
        created_from = None
    if "createdTo" in obj:
        created_to = obj["createdTo"]
        if not isinstance(created_to, str):
            raise ValueError("Expected str for created_to")
    else:
        created_to = None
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
    if "modes" in obj:
        modes = obj["modes"]
        if not isinstance(modes, list):
            raise ValueError("Expected list for modes")
        for i, item in enumerate(modes):
            item = _deserialize_subscription_customer_mode_filter(item)
            modes[i] = item
    else:
        modes = None
    if "paymentMethods" in obj:
        payment_methods = obj["paymentMethods"]
        if not isinstance(payment_methods, list):
            raise ValueError("Expected list for payment_methods")
        for i, item in enumerate(payment_methods):
            item = _deserialize_subscription_customer_payment_method_filter(item)
            payment_methods[i] = item
    else:
        payment_methods = None
    if "statuses" in obj:
        statuses = obj["statuses"]
        if not isinstance(statuses, list):
            raise ValueError("Expected list for statuses")
        for i, item in enumerate(statuses):
            item = _deserialize_subscription_customer_status(item)
            statuses[i] = item
    else:
        statuses = None
    return SubscriptionCustomerFilterInput(created_from, created_to, id, name, email, phone_number, modes, payment_methods, statuses)
