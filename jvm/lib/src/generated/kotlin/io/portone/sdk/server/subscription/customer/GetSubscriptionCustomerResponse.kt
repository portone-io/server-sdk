package io.portone.sdk.server.subscription.customer

import io.portone.sdk.server.common.SubscriptionCustomer
import kotlinx.serialization.Serializable

/** 구독 고객 조회 성공 응답 */
@Serializable
public data class GetSubscriptionCustomerResponse(
  /** 조회된 고객 */
  val customer: SubscriptionCustomer,
)


