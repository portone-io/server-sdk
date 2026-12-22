package io.portone.sdk.server.errors

import kotlin.String
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** 구독 고객에게 사용 가능한 빌링키가 없는 경우 */
@Serializable
@SerialName("SUBSCRIPTION_CUSTOMER_HAS_NO_BILLING_KEY")
internal data class SubscriptionCustomerHasNoBillingKeyError(
  override val message: String? = null,
) : ChargeTestSubscriptionError.Recognized, CreateSubscriptionCustomerError.Recognized, CreateSubscriptionError.Recognized, CreateSubscriptionInvoiceError.Recognized, RegenerateSubscriptionInvoiceError.Recognized, RetrySubscriptionInvoiceError.Recognized


