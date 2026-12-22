from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class IdentityVerificationNotVerifiedError:
    """본인인증 건이 인증 완료되지 않은 경우
    """
    message: Optional[str] = field(default=None)


def _serialize_identity_verification_not_verified_error(obj: IdentityVerificationNotVerifiedError) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["type"] = "IDENTITY_VERIFICATION_NOT_VERIFIED"
    if obj.message is not None:
        entity["message"] = obj.message
    return entity


def _deserialize_identity_verification_not_verified_error(obj: Any) -> IdentityVerificationNotVerifiedError:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "type" not in obj:
        raise KeyError("Missing required field 'type'")
    type = obj["type"]
    if type != "IDENTITY_VERIFICATION_NOT_VERIFIED":
        raise ValueError("Expected 'IDENTITY_VERIFICATION_NOT_VERIFIED' for type")
    if "message" in obj:
        message = obj["message"]
        if not isinstance(message, str):
            raise ValueError("Expected str for message")
    else:
        message = None
    return IdentityVerificationNotVerifiedError(message)
