package io.portone.sdk.server.common

import io.portone.sdk.server.common.SubscriptionInvoiceSettlementMethod
import kotlin.String
import kotlinx.serialization.Serializable

/** 구독 인보이스 수동 완납 정보 */
@Serializable
public data class SubscriptionInvoiceSettlement(
  /** 완납 방법 */
  val method: SubscriptionInvoiceSettlementMethod,
  /** 입금자명 */
  val depositorName: String? = null,
)


