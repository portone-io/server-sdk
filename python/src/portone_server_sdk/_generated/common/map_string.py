from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class Map_String:
    additional_properties: dict[str, str]
    """추가 데이터
    """


def _serialize_map_string(obj: Map_String) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity.update(obj.additional_properties)
    return entity


def _deserialize_map_string(obj: Any) -> Map_String:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    additional_properties = {}
    for key, value in obj.items():
        if key in []:
            continue
        if not isinstance(value, str):
            raise ValueError("Expected str for value")
        additional_properties[key] = value
    return Map_String(additional_properties)
