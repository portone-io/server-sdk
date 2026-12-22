package io.portone.sdk.server.subscription.invoice

import io.portone.sdk.server.common.SubscriptionInvoiceSettlementMethod
import io.portone.sdk.server.serializers.InstantSerializer
import java.time.Instant
import kotlin.String
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/**
 * 수동 완납
 *
 * 처리내역 시각은 처리한 시각이고, 실제 입금 시각은 paidAt입니다.
 */
@Serializable
@SerialName("SETTLED_MANUALLY")
public data class SubscriptionInvoiceEventSettledManually(
  /** 완납 방법 */
  val method: SubscriptionInvoiceSettlementMethod,
  /** 입금 시각 */
  val paidAt: @Serializable(InstantSerializer::class) Instant,
  /** 입금자명 */
  val depositorName: String? = null,
) : SubscriptionInvoiceEventDetail.Recognized


