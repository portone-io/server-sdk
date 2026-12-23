package io.portone.sdk.server.errors

import kotlin.String
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** 담긴 정기 상품들의 청구 주기가 서로 다르거나, 시작한 구독의 청구 주기와 다른 경우 */
@Serializable
@SerialName("SUBSCRIPTION_INTERVAL_MISMATCH")
internal data class SubscriptionIntervalMismatchError(
  override val message: String? = null,
) : CreateSubscriptionCustomerError.Recognized, CreateSubscriptionError.Recognized, PreRegisterSubscriptionError.Recognized, UpdateSubscriptionError.Recognized


