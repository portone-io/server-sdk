package io.portone.sdk.server.errors

import kotlin.String
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** 같은 아이디의 구독 할인이 이미 존재하는 경우 */
@Serializable
@SerialName("SUBSCRIPTION_DISCOUNT_ALREADY_EXISTS")
internal data class SubscriptionDiscountAlreadyExistsError(
  override val message: String? = null,
) : CreateSubscriptionDiscountError.Recognized


