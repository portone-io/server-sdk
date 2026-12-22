package io.portone.sdk.server.errors

import kotlin.String
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** 구독 할인의 적용 마감일이 지난 경우 */
@Serializable
@SerialName("SUBSCRIPTION_DISCOUNT_REDEEM_BY_PASSED")
internal data class SubscriptionDiscountRedeemByPassedError(
  override val message: String? = null,
) : AddSubscriptionDiscountError.Recognized, CreateSubscriptionCustomerError.Recognized, CreateSubscriptionError.Recognized, PreRegisterSubscriptionError.Recognized


