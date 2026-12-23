package io.portone.sdk.server.subscription.invoice

import io.portone.sdk.server.common.SubscriptionInvoice
import kotlinx.serialization.Serializable

/** 구독 인보이스 재생성 성공 응답 */
@Serializable
public data class RegenerateSubscriptionInvoiceResponse(
  /** 새로 만들어진 인보이스 */
  val invoice: SubscriptionInvoice,
)


