package io.portone.sdk.server.errors

import kotlin.String
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** 같은 아이디의 구독 상품이 이미 존재하는 경우 */
@Serializable
@SerialName("SUBSCRIPTION_PRODUCT_ALREADY_EXISTS")
internal data class SubscriptionProductAlreadyExistsError(
  override val message: String? = null,
) : CreateSubscriptionProductError.Recognized


