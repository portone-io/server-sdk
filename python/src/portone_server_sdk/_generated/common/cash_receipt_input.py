from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ..common.cash_receipt_input_type import CashReceiptInputType, _deserialize_cash_receipt_input_type, _serialize_cash_receipt_input_type
from ..common.issue_cash_receipt_customer_input_identity_number_type import IssueCashReceiptCustomerInputIdentityNumberType, _deserialize_issue_cash_receipt_customer_input_identity_number_type, _serialize_issue_cash_receipt_customer_input_identity_number_type

@dataclass
class CashReceiptInput:
    """현금영수증 입력 정보
    """
    type: CashReceiptInputType
    """현금영수증 유형
    """
    customer_identity_number: Optional[str] = field(default=None)
    """사용자 식별 번호

    미발행 유형 선택 시 입력하지 않습니다.
    """
    customer_identity_number_type: Optional[IssueCashReceiptCustomerInputIdentityNumberType] = field(default=None)
    """사용자 식별 번호 유형

    사용자 식별 번호가 어떤 종류의 번호인지 명시합니다.
    """


def _serialize_cash_receipt_input(obj: CashReceiptInput) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["type"] = _serialize_cash_receipt_input_type(obj.type)
    if obj.customer_identity_number is not None:
        entity["customerIdentityNumber"] = obj.customer_identity_number
    if obj.customer_identity_number_type is not None:
        entity["customerIdentityNumberType"] = _serialize_issue_cash_receipt_customer_input_identity_number_type(obj.customer_identity_number_type)
    return entity


def _deserialize_cash_receipt_input(obj: Any) -> CashReceiptInput:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "type" not in obj:
        raise KeyError("Missing required field 'type'")
    type = obj["type"]
    type = _deserialize_cash_receipt_input_type(type)
    if "customerIdentityNumber" in obj:
        customer_identity_number = obj["customerIdentityNumber"]
        if not isinstance(customer_identity_number, str):
            raise ValueError("Expected str for customer_identity_number")
    else:
        customer_identity_number = None
    if "customerIdentityNumberType" in obj:
        customer_identity_number_type = obj["customerIdentityNumberType"]
        customer_identity_number_type = _deserialize_issue_cash_receipt_customer_input_identity_number_type(customer_identity_number_type)
    else:
        customer_identity_number_type = None
    return CashReceiptInput(type, customer_identity_number, customer_identity_number_type)
