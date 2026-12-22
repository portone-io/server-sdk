package io.portone.sdk.server.errors

import kotlin.String
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** 구독 할인의 통화가 구독의 통화와 다른 경우 */
@Serializable
@SerialName("SUBSCRIPTION_DISCOUNT_CURRENCY_MISMATCH")
internal data class SubscriptionDiscountCurrencyMismatchError(
  override val message: String? = null,
) : AddSubscriptionDiscountError.Recognized, CreateSubscriptionCustomerError.Recognized, CreateSubscriptionError.Recognized, PreRegisterSubscriptionError.Recognized


