package io.portone.sdk.server.errors

import kotlin.String
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** 요청된 구독 인보이스가 존재하지 않는 경우 */
@Serializable
@SerialName("SUBSCRIPTION_INVOICE_NOT_FOUND")
internal data class SubscriptionInvoiceNotFoundError(
  override val message: String? = null,
) : CancelSubscriptionInvoiceError.Recognized, GetSubscriptionInvoiceError.Recognized, RegenerateSubscriptionInvoiceError.Recognized, RetrySubscriptionInvoiceError.Recognized, SettleSubscriptionInvoiceError.Recognized


