package io.portone.sdk.server.subscription.customer

import kotlin.String
import kotlinx.serialization.Serializable

/** 구독 고객 결제수단 해지 입력 정보 */
@Serializable
internal data class RevokeSubscriptionCustomerPaymentMethodBody(
  /**
   * 상점 아이디
   *
   * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
   */
  val storeId: String? = null,
  /**
   * 해지 사유
   *
   * 일부 결제사가 필수로 요구하므로 채워 보내는 것을 권장합니다.
   */
  val reason: String? = null,
)


