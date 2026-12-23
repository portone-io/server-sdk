package io.portone.sdk.server.subscription

import io.portone.sdk.server.subscription.SubscriptionInvoicePreview
import kotlinx.serialization.Serializable

/** 다음 인보이스 미리보기 성공 응답 */
@Serializable
public data class PreviewSubscriptionInvoiceResponse(
  /**
   * 미리보기 결과
   *
   * 일시중지·종료·첫 회차 미수납 상태이거나 청구가 중지된 상품이 담겼거나 종료일을 넘어 청구할 회차가 없으면 없습니다.
   */
  val preview: SubscriptionInvoicePreview? = null,
)


