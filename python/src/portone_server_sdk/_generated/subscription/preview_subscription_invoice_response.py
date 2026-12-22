from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ..subscription.subscription_invoice_preview import SubscriptionInvoicePreview, _deserialize_subscription_invoice_preview, _serialize_subscription_invoice_preview

@dataclass
class PreviewSubscriptionInvoiceResponse:
    """다음 인보이스 미리보기 성공 응답
    """
    preview: Optional[SubscriptionInvoicePreview] = field(default=None)
    """미리보기 결과

    일시중지·종료·첫 회차 미수납 상태이거나 청구가 중지된 상품이 담겼거나 종료일을 넘어 청구할 회차가 없으면 없습니다.
    """


def _serialize_preview_subscription_invoice_response(obj: PreviewSubscriptionInvoiceResponse) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    if obj.preview is not None:
        entity["preview"] = _serialize_subscription_invoice_preview(obj.preview)
    return entity


def _deserialize_preview_subscription_invoice_response(obj: Any) -> PreviewSubscriptionInvoiceResponse:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "preview" in obj:
        preview = obj["preview"]
        preview = _deserialize_subscription_invoice_preview(preview)
    else:
        preview = None
    return PreviewSubscriptionInvoiceResponse(preview)
