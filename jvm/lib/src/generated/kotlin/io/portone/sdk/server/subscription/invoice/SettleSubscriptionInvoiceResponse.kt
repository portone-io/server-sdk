package io.portone.sdk.server.subscription.invoice

import io.portone.sdk.server.common.SubscriptionInvoice
import kotlinx.serialization.Serializable

/** 구독 인보이스 수동 완납 성공 응답 */
@Serializable
public data class SettleSubscriptionInvoiceResponse(
  /** 반영된 인보이스 */
  val invoice: SubscriptionInvoice,
)


