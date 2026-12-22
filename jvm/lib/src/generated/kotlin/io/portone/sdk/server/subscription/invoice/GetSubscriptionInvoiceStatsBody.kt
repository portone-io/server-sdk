package io.portone.sdk.server.subscription.invoice

import io.portone.sdk.server.subscription.invoice.SubscriptionInvoiceFilterInput
import kotlin.String
import kotlinx.serialization.Serializable

/** 구독 인보이스 집계 조회 입력 정보 */
@Serializable
internal data class GetSubscriptionInvoiceStatsBody(
  /**
   * 상점 아이디
   *
   * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
   */
  val storeId: String? = null,
  /** 조회 조건 */
  val filter: SubscriptionInvoiceFilterInput? = null,
)


