package io.portone.sdk.server.subscription.invoice

import io.portone.sdk.server.common.SubscriptionInvoicePaymentFailure
import io.portone.sdk.server.subscription.invoice.SubscriptionInvoicePaymentAttempt
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** 결제 실패 */
@Serializable
@SerialName("PAYMENT_FAILED")
public data class SubscriptionInvoiceEventPaymentFailed(
  /** 결제 시도 */
  val attempt: SubscriptionInvoicePaymentAttempt,
  /** 실패 정보 */
  val failure: SubscriptionInvoicePaymentFailure,
) : SubscriptionInvoiceEventDetail.Recognized


