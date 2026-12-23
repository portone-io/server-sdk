package io.portone.sdk.server.subscription.customer

import io.portone.sdk.server.common.Subscription
import io.portone.sdk.server.common.SubscriptionCustomer
import kotlinx.serialization.Serializable

/** 구독 고객 등록 성공 응답 */
@Serializable
public data class CreateSubscriptionCustomerResponse(
  /** 등록된 고객 */
  val customer: SubscriptionCustomer,
  /**
   * 함께 만들어진 구독
   *
   * 구독 정보를 함께 보낸 경우에만 존재합니다.
   */
  val subscription: Subscription? = null,
)


