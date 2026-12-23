package io.portone.sdk.server.subscription.customer

import io.portone.sdk.server.common.PageInput
import io.portone.sdk.server.common.SubscriptionStatus
import kotlin.String
import kotlinx.serialization.Serializable

/** 고객의 구독 다건 조회 입력 정보 */
@Serializable
internal data class GetSubscriptionCustomerSubscriptionsBody(
  /**
   * 상점 아이디
   *
   * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
   */
  val storeId: String? = null,
  /** 페이지 정보 */
  val page: PageInput,
  /** 구독 상태 */
  val status: SubscriptionStatus? = null,
)


