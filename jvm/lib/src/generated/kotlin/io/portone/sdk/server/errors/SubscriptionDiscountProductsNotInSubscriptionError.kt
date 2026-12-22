package io.portone.sdk.server.errors

import kotlin.Array
import kotlin.String
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** 구독 할인의 적용 대상 상품이 구독에 담겨 있지 않은 경우 */
@Serializable
@SerialName("SUBSCRIPTION_DISCOUNT_PRODUCTS_NOT_IN_SUBSCRIPTION")
internal data class SubscriptionDiscountProductsNotInSubscriptionError(
  override val message: String? = null,
  /** 구독에 담겨 있지 않은 상품 아이디 */
  val productIds: List<String>,
) : AddSubscriptionDiscountError.Recognized, CreateSubscriptionCustomerError.Recognized, CreateSubscriptionError.Recognized, PreRegisterSubscriptionError.Recognized


