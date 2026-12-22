from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class SubscriptionInvoiceEmailFromEmailCompany:
    """우리 회사 이메일

    상점이 인증한 발신 도메인에 localPart를 붙인 주소로 보냅니다. 인증한 도메인이 없으면 이 발신 이메일을 쓰는 템플릿을 활성화할 수 없고, 활성화한 뒤 도메인이 없어지면 메일을 보내지 않습니다.
    """
    """인보이스 메일 발신 이메일
    """
    local_part: str
    """이메일 주소의 @ 앞부분

    64자 이하의 영문, 숫자, _, +, -로 입력하고 마침표(.)는 그 사이에만 쓸 수 있습니다.
    """


def _serialize_subscription_invoice_email_from_email_company(obj: SubscriptionInvoiceEmailFromEmailCompany) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["type"] = "COMPANY"
    entity["localPart"] = obj.local_part
    return entity


def _deserialize_subscription_invoice_email_from_email_company(obj: Any) -> SubscriptionInvoiceEmailFromEmailCompany:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "type" not in obj:
        raise KeyError("Missing required field 'type'")
    type = obj["type"]
    if type != "COMPANY":
        raise ValueError("Expected 'COMPANY' for type")
    if "localPart" not in obj:
        raise KeyError("Missing required field 'localPart'")
    local_part = obj["localPart"]
    if not isinstance(local_part, str):
        raise ValueError("Expected str for local_part")
    return SubscriptionInvoiceEmailFromEmailCompany(local_part)
