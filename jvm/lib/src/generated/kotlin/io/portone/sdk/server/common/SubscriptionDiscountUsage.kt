package io.portone.sdk.server.common

import io.portone.sdk.server.common.SubscriptionDiscountAppliesTo
import io.portone.sdk.server.common.SubscriptionDiscountDuration
import io.portone.sdk.server.common.SubscriptionDiscountUsageStatus
import io.portone.sdk.server.serializers.InstantSerializer
import java.time.Instant
import kotlin.String
import kotlinx.serialization.Serializable

/**
 * 구독 할인 사용 현황
 *
 * 구독에 붙어 있는 할인의 적용 범위·지속 방식과 남은 회차, 상태입니다. 할인 금액 조건은 할인 아이디로 조회합니다.
 */
@Serializable
public data class SubscriptionDiscountUsage(
  /** 할인 아이디 */
  val discountId: String,
  /** 구독에 연결한 시각 */
  val appliedAt: @Serializable(InstantSerializer::class) Instant,
  /**
   * 남은 적용 회차
   *
   * 소진 없이 계속 적용되는 할인은 없습니다.
   */
  val remainingCount: Int? = null,
  /** 사용 상태 */
  val status: SubscriptionDiscountUsageStatus,
  /** 적용 범위 */
  val appliesTo: SubscriptionDiscountAppliesTo,
  /** 지속 방식 */
  val duration: SubscriptionDiscountDuration,
)


