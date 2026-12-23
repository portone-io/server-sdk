package io.portone.sdk.server.subscription.customer

import io.portone.sdk.server.subscription.customer.SubscriptionCustomerDeleteItem
import kotlinx.serialization.Serializable

/** 구독 고객 일괄 삭제 성공 응답 */
@Serializable
public data class DeleteSubscriptionCustomersResponse(
  /**
   * 건별 결과
   *
   * 요청한 순서대로입니다.
   */
  val items: List<SubscriptionCustomerDeleteItem>,
)


