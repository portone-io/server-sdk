from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ...common.map_string import Map_String, _deserialize_map_string, _serialize_map_string
from ...common.subscription_product_tax_type import SubscriptionProductTaxType, _deserialize_subscription_product_tax_type, _serialize_subscription_product_tax_type

@dataclass
class UpdateSubscriptionProductBody:
    """구독 상품 수정 입력 정보

    입력한 필드만 고칩니다. 생성할 때 필수인 필드는 null을 보내도 무시됩니다.
    """
    store_id: Optional[str] = field(default=None)
    """상점 아이디

    접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
    """
    name: Optional[str] = field(default=None)
    """상품명
    """
    description: Optional[str] = field(default=None)
    """상품 설명

    null을 보내면 지웁니다.
    """
    amount: Optional[int] = field(default=None)
    """상품 가격
    (int64)
    """
    tax_type: Optional[SubscriptionProductTaxType] = field(default=None)
    """과세 구분

    변경하면 이후에 생성되는 인보이스부터 반영됩니다.
    """
    metadata: Optional[Map_String] = field(default=None)
    """사용자 정의 데이터

    입력한 값으로 전체를 교체합니다. null을 보내도 무시됩니다.
    """


def _serialize_update_subscription_product_body(obj: UpdateSubscriptionProductBody) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    if obj.store_id is not None:
        entity["storeId"] = obj.store_id
    if obj.name is not None:
        entity["name"] = obj.name
    if obj.description is not None:
        entity["description"] = obj.description
    if obj.amount is not None:
        entity["amount"] = obj.amount
    if obj.tax_type is not None:
        entity["taxType"] = _serialize_subscription_product_tax_type(obj.tax_type)
    if obj.metadata is not None:
        entity["metadata"] = _serialize_map_string(obj.metadata)
    return entity


def _deserialize_update_subscription_product_body(obj: Any) -> UpdateSubscriptionProductBody:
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
    if "description" in obj:
        description = obj["description"]
        if not isinstance(description, str):
            raise ValueError("Expected str for description")
    else:
        description = None
    if "amount" in obj:
        amount = obj["amount"]
        if not isinstance(amount, int):
            raise ValueError("Expected int for amount")
    else:
        amount = None
    if "taxType" in obj:
        tax_type = obj["taxType"]
        tax_type = _deserialize_subscription_product_tax_type(tax_type)
    else:
        tax_type = None
    if "metadata" in obj:
        metadata = obj["metadata"]
        metadata = _deserialize_map_string(metadata)
    else:
        metadata = None
    return UpdateSubscriptionProductBody(store_id, name, description, amount, tax_type, metadata)
