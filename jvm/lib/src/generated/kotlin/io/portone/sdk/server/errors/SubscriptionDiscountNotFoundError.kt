package io.portone.sdk.server.errors

import kotlin.String
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** 요청된 구독 할인이 존재하지 않는 경우 */
@Serializable
@SerialName("SUBSCRIPTION_DISCOUNT_NOT_FOUND")
internal data class SubscriptionDiscountNotFoundError(
  override val message: String? = null,
) : AddSubscriptionDiscountError.Recognized, ArchiveSubscriptionDiscountError.Recognized, CreateSubscriptionCustomerError.Recognized, CreateSubscriptionError.Recognized, GetSubscriptionDiscountError.Recognized, PreRegisterSubscriptionError.Recognized, UnarchiveSubscriptionDiscountError.Recognized, UpdateSubscriptionDiscountError.Recognized


