package io.portone.sdk.server.subscription.customer

import kotlin.String
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/**
 * 그 건을 처리하다 오류가 발생한 경우
 *
 * 반영 여부는 고객을 다시 조회해 확인해야 합니다.
 */
@Serializable
@SerialName("INTERNAL")
public data class SubscriptionCustomerBulkFailureInternal(
  override val message: String? = null,
) : SubscriptionCustomerBulkFailure.Recognized


