package io.portone.sdk.server.subscription.invoice

import io.portone.sdk.server.subscription.invoice.SubscriptionInvoicePaymentAttempt
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** 결제 승인 */
@Serializable
@SerialName("PAYMENT_SUCCEEDED")
public data class SubscriptionInvoiceEventPaymentSucceeded(
  /** 결제 시도 */
  val attempt: SubscriptionInvoicePaymentAttempt,
) : SubscriptionInvoiceEventDetail.Recognized


