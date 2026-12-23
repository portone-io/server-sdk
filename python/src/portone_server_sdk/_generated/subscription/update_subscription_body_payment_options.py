from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ..common.country import Country, _deserialize_country, _serialize_country
from ..common.locale import Locale, _deserialize_locale, _serialize_locale
from ..common.payment_product_type import PaymentProductType, _deserialize_payment_product_type, _serialize_payment_product_type

@dataclass
class UpdateSubscriptionBodyPaymentOptions:
    """구독 결제 옵션 수정 입력

    입력한 필드만 고칩니다. null을 보내면 그 필드를 지웁니다.
    """
    locale: Optional[Locale] = field(default=None)
    """결제 시 사용할 언어

    엑심베이의 경우 필수 입력입니다.
    """
    product_type: Optional[PaymentProductType] = field(default=None)
    """상품 유형
    """
    installment_month: Optional[int] = field(default=None)
    """할부 개월 수
    (int32)
    """
    use_free_interest_from_merchant: Optional[bool] = field(default=None)
    """무이자 할부 이자를 고객사가 부담할지 여부
    """
    use_card_point: Optional[bool] = field(default=None)
    """카드 포인트 사용 여부
    """
    country: Optional[Country] = field(default=None)
    """결제 국가
    """
    bypass: Optional[dict] = field(default=None)
    """PG사별 추가 파라미터 ("PG사별 연동 가이드" 참고)
    """
    custom_data: Optional[str] = field(default=None)
    """사용자 지정 데이터
    """


def _serialize_update_subscription_body_payment_options(obj: UpdateSubscriptionBodyPaymentOptions) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    if obj.locale is not None:
        entity["locale"] = _serialize_locale(obj.locale)
    if obj.product_type is not None:
        entity["productType"] = _serialize_payment_product_type(obj.product_type)
    if obj.installment_month is not None:
        entity["installmentMonth"] = obj.installment_month
    if obj.use_free_interest_from_merchant is not None:
        entity["useFreeInterestFromMerchant"] = obj.use_free_interest_from_merchant
    if obj.use_card_point is not None:
        entity["useCardPoint"] = obj.use_card_point
    if obj.country is not None:
        entity["country"] = _serialize_country(obj.country)
    if obj.bypass is not None:
        entity["bypass"] = obj.bypass
    if obj.custom_data is not None:
        entity["customData"] = obj.custom_data
    return entity


def _deserialize_update_subscription_body_payment_options(obj: Any) -> UpdateSubscriptionBodyPaymentOptions:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "locale" in obj:
        locale = obj["locale"]
        locale = _deserialize_locale(locale)
    else:
        locale = None
    if "productType" in obj:
        product_type = obj["productType"]
        product_type = _deserialize_payment_product_type(product_type)
    else:
        product_type = None
    if "installmentMonth" in obj:
        installment_month = obj["installmentMonth"]
        if not isinstance(installment_month, int):
            raise ValueError("Expected int for installment_month")
    else:
        installment_month = None
    if "useFreeInterestFromMerchant" in obj:
        use_free_interest_from_merchant = obj["useFreeInterestFromMerchant"]
        if not isinstance(use_free_interest_from_merchant, bool):
            raise ValueError("Expected bool for use_free_interest_from_merchant")
    else:
        use_free_interest_from_merchant = None
    if "useCardPoint" in obj:
        use_card_point = obj["useCardPoint"]
        if not isinstance(use_card_point, bool):
            raise ValueError("Expected bool for use_card_point")
    else:
        use_card_point = None
    if "country" in obj:
        country = obj["country"]
        country = _deserialize_country(country)
    else:
        country = None
    if "bypass" in obj:
        bypass = obj["bypass"]
        if not isinstance(bypass, dict):
            raise ValueError("Expected dict for bypass")
    else:
        bypass = None
    if "customData" in obj:
        custom_data = obj["customData"]
        if not isinstance(custom_data, str):
            raise ValueError("Expected str for custom_data")
    else:
        custom_data = None
    return UpdateSubscriptionBodyPaymentOptions(locale, product_type, installment_month, use_free_interest_from_merchant, use_card_point, country, bypass, custom_data)
