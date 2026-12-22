package io.portone.sdk.server.subscription.customer

import io.portone.sdk.server.common.PageInfo
import io.portone.sdk.server.common.SubscriptionCustomer
import io.portone.sdk.server.subscription.customer.SubscriptionCustomerModeCount
import kotlinx.serialization.Serializable

/** 구독 고객 다건 조회 성공 응답 */
@Serializable
public data class GetSubscriptionCustomersResponse(
  /** 조회된 고객 리스트 */
  val items: List<SubscriptionCustomer>,
  /**
   * 페이지 정보
   *
   * 총 건수는 조회 조건을 모두 적용한 고객 수입니다.
   */
  val page: PageInfo,
  /**
   * 결제 구분별 고객 수
   *
   * 조회 조건에서 결제 구분 리스트만 빼고 센 고객 수입니다. 해당하는 고객이 없는 구분도 0으로 포함됩니다.
   */
  val modeCounts: List<SubscriptionCustomerModeCount>,
)


