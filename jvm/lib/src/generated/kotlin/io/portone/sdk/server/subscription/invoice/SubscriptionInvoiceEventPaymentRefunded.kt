package io.portone.sdk.server.subscription.invoice

import io.portone.sdk.server.common.SubscriptionInvoiceRefund
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/**
 * 결제 환불
 *
 * 결제 건이 취소됐습니다. 부분 취소마다 한 줄입니다.
 */
@Serializable
@SerialName("PAYMENT_REFUNDED")
public data class SubscriptionInvoiceEventPaymentRefunded(
  /** 환불 */
  val refund: SubscriptionInvoiceRefund,
) : SubscriptionInvoiceEventDetail.Recognized


