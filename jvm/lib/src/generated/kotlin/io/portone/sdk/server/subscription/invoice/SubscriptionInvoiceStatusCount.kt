package io.portone.sdk.server.subscription.invoice

import io.portone.sdk.server.common.SubscriptionInvoiceStatus
import kotlinx.serialization.Serializable

/** 구독 인보이스 상태별 건수 */
@Serializable
public data class SubscriptionInvoiceStatusCount(
  /** 인보이스 상태 */
  val status: SubscriptionInvoiceStatus,
  /** 건수 */
  val count: Long,
)


