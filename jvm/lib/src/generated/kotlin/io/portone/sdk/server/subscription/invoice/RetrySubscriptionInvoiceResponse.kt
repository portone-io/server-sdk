package io.portone.sdk.server.subscription.invoice

import io.portone.sdk.server.common.SubscriptionInvoice
import kotlinx.serialization.Serializable

/** 구독 인보이스 결제 재시도 성공 응답 */
@Serializable
public data class RetrySubscriptionInvoiceResponse(
  /** 반영된 인보이스 */
  val invoice: SubscriptionInvoice,
)


