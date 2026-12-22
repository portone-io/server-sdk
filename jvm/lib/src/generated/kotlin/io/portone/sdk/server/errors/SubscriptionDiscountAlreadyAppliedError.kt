package io.portone.sdk.server.errors

import kotlin.String
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** 같은 구독 할인이 이미 붙어 있는 경우 */
@Serializable
@SerialName("SUBSCRIPTION_DISCOUNT_ALREADY_APPLIED")
internal data class SubscriptionDiscountAlreadyAppliedError(
  override val message: String? = null,
) : AddSubscriptionDiscountError.Recognized, CreateSubscriptionCustomerError.Recognized, CreateSubscriptionError.Recognized, PreRegisterSubscriptionError.Recognized


