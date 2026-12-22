package io.portone.sdk.server.subscription

import io.portone.sdk.server.common.SubscriptionDiscountAppliesTo
import io.portone.sdk.server.common.SubscriptionDiscountDuration
import kotlin.String
import kotlinx.serialization.Serializable

/** 구독 할인 추가 입력 정보 */
@Serializable
internal data class AddSubscriptionDiscountBody(
  /**
   * 상점 아이디
   *
   * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
   */
  val storeId: String? = null,
  /** 붙일 할인 아이디 */
  val discountId: String,
  /**
   * 적용 범위
   *
   * 같은 할인을 상품 범위로 여러 번 붙일 수 있으나 상품이 겹치면 안 되고, 구독 전체 범위는 하나만 둘 수 있습니다.
   */
  val appliesTo: SubscriptionDiscountAppliesTo,
  /** 지속 방식 */
  val duration: SubscriptionDiscountDuration,
)


