package io.portone.sdk.server.errors

import kotlin.String
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** 같은 아이디의 구독이 이미 존재하는 경우 */
@Serializable
@SerialName("SUBSCRIPTION_ALREADY_EXISTS")
internal data class SubscriptionAlreadyExistsError(
  override val message: String? = null,
) : CreateSubscriptionCustomerError.Recognized, CreateSubscriptionError.Recognized, PreRegisterSubscriptionError.Recognized


