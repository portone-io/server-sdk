package io.portone.sdk.server.errors

import kotlin.String
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** 인보이스 메일을 보내려는데 구독 고객의 이메일이 없는 경우 */
@Serializable
@SerialName("SUBSCRIPTION_CUSTOMER_EMAIL_REQUIRED")
internal data class SubscriptionCustomerEmailRequiredError(
  override val message: String? = null,
) : CreateSubscriptionCustomerError.Recognized, CreateSubscriptionError.Recognized, PreRegisterSubscriptionError.Recognized, UpdateSubscriptionCustomerError.Recognized, UpdateSubscriptionError.Recognized


