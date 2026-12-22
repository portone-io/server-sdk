package io.portone.sdk.server.subscription.customer

import kotlin.String
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/**
 * 구독 고객이 존재하지 않는 경우
 *
 * 삭제된 고객도 여기에 해당합니다.
 */
@Serializable
@SerialName("SUBSCRIPTION_CUSTOMER_NOT_FOUND")
public data class SubscriptionCustomerBulkFailureCustomerNotFound(
  override val message: String? = null,
) : SubscriptionCustomerBulkFailure.Recognized


