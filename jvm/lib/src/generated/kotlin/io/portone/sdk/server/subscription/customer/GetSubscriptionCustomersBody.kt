package io.portone.sdk.server.subscription.customer

import io.portone.sdk.server.common.Map_String
import io.portone.sdk.server.common.PageInput
import io.portone.sdk.server.subscription.customer.SubscriptionCustomerFilterInput
import kotlin.String
import kotlinx.serialization.Serializable

/** 구독 고객 다건 조회 입력 정보 */
@Serializable
internal data class GetSubscriptionCustomersBody(
  /**
   * 상점 아이디
   *
   * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
   */
  val storeId: String? = null,
  /** 페이지 정보 */
  val page: PageInput,
  /**
   * 사용자 정의 데이터
   *
   * 입력한 key-value가 모두 일치하는 고객만 조회합니다.
   */
  val metadata: Map_String? = null,
  /** 조회 조건 */
  val filter: SubscriptionCustomerFilterInput? = null,
)


