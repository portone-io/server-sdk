package io.portone.sdk.server.errors

import kotlin.String
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** 구독 상품이 보관되어 수정할 수 없는 경우 */
@Serializable
@SerialName("SUBSCRIPTION_PRODUCT_ARCHIVED")
internal data class SubscriptionProductArchivedError(
  override val message: String? = null,
) : CreateSubscriptionCustomerError.Recognized, CreateSubscriptionError.Recognized, PreRegisterSubscriptionError.Recognized, UpdateSubscriptionError.Recognized, UpdateSubscriptionProductError.Recognized


