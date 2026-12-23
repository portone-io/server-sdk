from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class DeleteIdentityVerificationResponse:
    """본인인증 삭제 성공 응답
    """
    pass


def _serialize_delete_identity_verification_response(obj: DeleteIdentityVerificationResponse) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    return entity


def _deserialize_delete_identity_verification_response(obj: Any) -> DeleteIdentityVerificationResponse:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    return DeleteIdentityVerificationResponse()
