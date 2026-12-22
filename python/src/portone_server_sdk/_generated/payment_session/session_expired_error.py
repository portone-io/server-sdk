from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class SessionExpiredError:
    """결제 세션이 만료된 경우
    """
    message: Optional[str] = field(default=None)


def _serialize_session_expired_error(obj: SessionExpiredError) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["type"] = "SESSION_EXPIRED"
    if obj.message is not None:
        entity["message"] = obj.message
    return entity


def _deserialize_session_expired_error(obj: Any) -> SessionExpiredError:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "type" not in obj:
        raise KeyError("Missing required field 'type'")
    type = obj["type"]
    if type != "SESSION_EXPIRED":
        raise ValueError("Expected 'SESSION_EXPIRED' for type")
    if "message" in obj:
        message = obj["message"]
        if not isinstance(message, str):
            raise ValueError("Expected str for message")
    else:
        message = None
    return SessionExpiredError(message)
