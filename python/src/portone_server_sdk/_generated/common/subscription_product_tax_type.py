from __future__ import annotations
from typing import Any, Literal, Optional, Union

SubscriptionProductTaxType = Union[Literal["TAXABLE", "TAX_FREE"], str]
"""구독 상품 과세 구분
"""


def _serialize_subscription_product_tax_type(obj: SubscriptionProductTaxType) -> Any:
    if isinstance(obj, dict):
        return obj
    return obj


def _deserialize_subscription_product_tax_type(obj: Any) -> SubscriptionProductTaxType:
    return obj
