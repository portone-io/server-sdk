package io.portone.sdk.server.errors

import kotlin.String
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** 구독에 사용할 수 있는 빌링키가 아닌 경우 */
@Serializable
@SerialName("SUBSCRIPTION_BILLING_KEY_NOT_FOUND")
internal data class SubscriptionBillingKeyNotFoundError(
  override val message: String? = null,
) : CreateSubscriptionCustomerError.Recognized


