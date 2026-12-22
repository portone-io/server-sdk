package io.portone.sdk.server.subscription

import io.portone.sdk.server.common.Map_String
import io.portone.sdk.server.common.SubscriptionIntervalUnit
import io.portone.sdk.server.subscription.SubscriptionLatestInvoiceStatusFilter
import kotlin.String
import kotlinx.serialization.Serializable

/** 구독 집계 조회 입력 정보 */
@Serializable
internal data class GetSubscriptionStatsBody(
  /**
   * 상점 아이디
   *
   * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
   */
  val storeId: String? = null,
  /** 고객 아이디 */
  val customerId: String? = null,
  /**
   * 사용자 정의 데이터
   *
   * 입력한 key-value가 모두 일치하는 구독만 셉니다.
   */
  val metadata: Map_String? = null,
  /**
   * 청구 주기 단위 리스트
   *
   * 미입력 시 모든 청구 주기를 셉니다. 청구 주기가 없는 구독은 이 조건을 입력하면 세지 않습니다.
   */
  val intervalUnits: List<SubscriptionIntervalUnit>? = null,
  /**
   * 마지막 인보이스 상태 리스트
   *
   * 미입력 시 마지막 인보이스 상태와 관계없이 셉니다.
   */
  val latestInvoiceStatuses: List<SubscriptionLatestInvoiceStatusFilter>? = null,
)


