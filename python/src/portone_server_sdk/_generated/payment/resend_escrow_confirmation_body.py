from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class ResendEscrowConfirmationBody:
    """구매확정 요청 메일 재발송 입력 정보
    """
    store_id: Optional[str] = field(default=None)
    """상점 아이디
    """
    email: Optional[str] = field(default=None)
    """이번 발송에만 사용할 이메일 주소
    """


def _serialize_resend_escrow_confirmation_body(obj: ResendEscrowConfirmationBody) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    if obj.store_id is not None:
        entity["storeId"] = obj.store_id
    if obj.email is not None:
        entity["email"] = obj.email
    return entity


def _deserialize_resend_escrow_confirmation_body(obj: Any) -> ResendEscrowConfirmationBody:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "storeId" in obj:
        store_id = obj["storeId"]
        if not isinstance(store_id, str):
            raise ValueError("Expected str for store_id")
    else:
        store_id = None
    if "email" in obj:
        email = obj["email"]
        if not isinstance(email, str):
            raise ValueError("Expected str for email")
    else:
        email = None
    return ResendEscrowConfirmationBody(store_id, email)
