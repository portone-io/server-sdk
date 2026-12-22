package io.portone.sdk.server.subscription.customer

import kotlin.Array
import kotlin.String
import kotlinx.serialization.Serializable

/** 구독 고객 일괄 휴면 전환 입력 정보 */
@Serializable
internal data class MarkSubscriptionCustomersDormantBody(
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
)


