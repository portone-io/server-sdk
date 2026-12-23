package io.portone.sdk.server.subscription.discount

import io.portone.sdk.server.common.Currency
import io.portone.sdk.server.common.SubscriptionDiscountType
import io.portone.sdk.server.serializers.InstantSerializer
import java.time.Instant
import kotlin.String
import kotlinx.serialization.Serializable

/**
 * 구독 할인
 *
 * 얼마를 깎는지만 정합니다. 무엇에 몇 회차 적용할지는 구독에 붙일 때 정합니다.
 */
@Serializable
public data class SubscriptionDiscount(
  /**
   * 할인 아이디
   *
   * 고객사가 직접 부여하거나 미입력 시 자동 생성됩니다.
   */
  val id: String,
  /**
   * 할인명
   *
   * 인보이스와 화면에 표시됩니다.
   */
  val name: String,
  /** 할인 유형 */
  val type: SubscriptionDiscountType,
  /**
   * 할인 값
   *
   * 정률은 1~100, 정액은 금액입니다.
   */
  val value: Long,
  /**
   * 통화
   *
   * 정액 할인에만 존재합니다.
   */
  val currency: Currency? = null,
  /**
   * 적용 마감일
   *
   * 이 날이 지나면 구독에 새로 붙일 수 없습니다.
   * (yyyy-MM-dd)
   */
  val redeemBy: String? = null,
  /**
   * 보관 여부
   *
   * 보관된 할인은 새로 붙일 수 없고, 이미 붙은 구독에서는 잔여 회차까지 적용됩니다.
   */
  val archived: Boolean,
  /** 생성 시각 */
  val createdAt: @Serializable(InstantSerializer::class) Instant,
  /** 수정 시각 */
  val updatedAt: @Serializable(InstantSerializer::class) Instant,
)


