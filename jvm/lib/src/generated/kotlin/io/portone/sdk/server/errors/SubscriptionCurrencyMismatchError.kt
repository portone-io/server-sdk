package io.portone.sdk.server.errors

import kotlin.String
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** 담긴 상품들의 통화가 서로 다르거나, 시작한 구독의 통화 또는 붙어 있는 정액 할인의 통화와 다른 경우 */
@Serializable
@SerialName("SUBSCRIPTION_CURRENCY_MISMATCH")
internal data class SubscriptionCurrencyMismatchError(
  override val message: String? = null,
) : CreateSubscriptionCustomerError.Recognized, CreateSubscriptionError.Recognized, PreRegisterSubscriptionError.Recognized, UpdateSubscriptionError.Recognized


