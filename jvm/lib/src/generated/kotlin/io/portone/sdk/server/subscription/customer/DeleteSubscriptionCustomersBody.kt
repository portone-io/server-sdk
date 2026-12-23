package io.portone.sdk.server.subscription.customer

import io.portone.sdk.server.subscription.customer.SubscriptionCustomerDeleteReason
import kotlin.Array
import kotlin.String
import kotlinx.serialization.Serializable

/** 구독 고객 일괄 삭제 입력 정보 */
@Serializable
internal data class DeleteSubscriptionCustomersBody(
  /**
   * 상점 아이디
   *
   * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
   */
  val storeId: String? = null,
  /**
   * 고객 아이디 리스트
   *
   * 최대 100건이며 겹치면 안 됩니다.
   */
  val customerIds: List<String>,
  /**
   * 삭제 사유
   *
   * 고른 고객 모두에 똑같이 기록합니다.
   */
  val reason: SubscriptionCustomerDeleteReason,
  /**
   * 상세 사유
   *
   * 삭제 사유가 기타일 때만 입력할 수 있으며 500자까지입니다. 저장하지 않고 빌링키 해지 사유로 결제사에만 전달합니다.
   */
  val reasonDetail: String? = null,
)


