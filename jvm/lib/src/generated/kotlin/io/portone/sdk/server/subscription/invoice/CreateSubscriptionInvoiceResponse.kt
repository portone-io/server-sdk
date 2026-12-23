package io.portone.sdk.server.subscription.invoice

import io.portone.sdk.server.common.SubscriptionInvoice
import kotlinx.serialization.Serializable

/** 구독 인보이스 수동 청구 성공 응답 */
@Serializable
public data class CreateSubscriptionInvoiceResponse(
  /** 생성된 인보이스 */
  val invoice: SubscriptionInvoice,
)


