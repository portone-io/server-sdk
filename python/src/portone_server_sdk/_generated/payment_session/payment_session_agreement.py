from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class PaymentSessionAgreement:
    """결제 세션 약관
    """
    name: str
    """약관 이름
    """
    url: str
    """약관 URL
    """


def _serialize_payment_session_agreement(obj: PaymentSessionAgreement) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["name"] = obj.name
    entity["url"] = obj.url
    return entity


def _deserialize_payment_session_agreement(obj: Any) -> PaymentSessionAgreement:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "name" not in obj:
        raise KeyError("Missing required field 'name'")
    name = obj["name"]
    if not isinstance(name, str):
        raise ValueError("Expected str for name")
    if "url" not in obj:
        raise KeyError("Missing required field 'url'")
    url = obj["url"]
    if not isinstance(url, str):
        raise ValueError("Expected str for url")
    return PaymentSessionAgreement(name, url)
