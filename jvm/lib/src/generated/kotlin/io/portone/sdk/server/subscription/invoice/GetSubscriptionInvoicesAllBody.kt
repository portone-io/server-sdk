package io.portone.sdk.server.subscription.invoice

import io.portone.sdk.server.common.PageInput
import io.portone.sdk.server.common.SortOrder
import io.portone.sdk.server.common.SubscriptionInvoiceStatus
import io.portone.sdk.server.subscription.invoice.SubscriptionInvoiceFilterInput
import io.portone.sdk.server.subscription.invoice.SubscriptionInvoiceSortBy
import kotlin.String
import kotlinx.serialization.Serializable

/** 구독 인보이스 다건 조회 입력 정보 */
@Serializable
internal data class GetSubscriptionInvoicesAllBody(
  /**
   * 상점 아이디
   *
   * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
   */
  val storeId: String? = null,
  /** 페이지 정보 */
  val page: PageInput,
  /**
   * 인보이스 상태 리스트
   *
   * 미입력 시 모든 상태를 조회합니다.
   */
  val statuses: List<SubscriptionInvoiceStatus>? = null,
  /** 조회 조건 */
  val filter: SubscriptionInvoiceFilterInput? = null,
  /**
   * 정렬 기준
   *
   * 미입력 시 조회 기준 시점입니다.
   */
  val sortBy: SubscriptionInvoiceSortBy? = null,
  /**
   * 정렬 방향
   *
   * 미입력 시 내림차순입니다.
   */
  val sortOrder: SortOrder? = null,
)


