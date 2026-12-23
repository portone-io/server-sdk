package io.portone.sdk.server.subscription.customer

import io.portone.sdk.server.common.SubscriptionCustomer
import kotlinx.serialization.Serializable

/** 구독 고객 정보 수정 성공 응답 */
@Serializable
public data class UpdateSubscriptionCustomerResponse(
  /** 수정된 고객 */
  val customer: SubscriptionCustomer,
)


