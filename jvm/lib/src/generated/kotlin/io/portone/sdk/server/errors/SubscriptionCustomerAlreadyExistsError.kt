package io.portone.sdk.server.errors

import kotlin.String
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/**
 * 같은 아이디의 구독 고객이 이미 존재하는 경우
 *
 * 삭제된 고객의 아이디도 다시 쓸 수 없습니다.
 */
@Serializable
@SerialName("SUBSCRIPTION_CUSTOMER_ALREADY_EXISTS")
internal data class SubscriptionCustomerAlreadyExistsError(
  override val message: String? = null,
) : CreateSubscriptionCustomerError.Recognized


