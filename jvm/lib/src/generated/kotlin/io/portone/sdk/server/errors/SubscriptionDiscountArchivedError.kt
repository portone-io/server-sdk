package io.portone.sdk.server.errors

import kotlin.String
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** 구독 할인이 보관된 경우 */
@Serializable
@SerialName("SUBSCRIPTION_DISCOUNT_ARCHIVED")
internal data class SubscriptionDiscountArchivedError(
  override val message: String? = null,
) : AddSubscriptionDiscountError.Recognized, CreateSubscriptionCustomerError.Recognized, CreateSubscriptionError.Recognized, PreRegisterSubscriptionError.Recognized


