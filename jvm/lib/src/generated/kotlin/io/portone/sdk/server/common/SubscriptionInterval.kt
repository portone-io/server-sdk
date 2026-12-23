package io.portone.sdk.server.common

import io.portone.sdk.server.common.SubscriptionIntervalUnit
import kotlinx.serialization.Serializable

/** 구독 주기 */
@Serializable
public data class SubscriptionInterval(
  /** 주기 단위 */
  val unit: SubscriptionIntervalUnit,
  /**
   * 주기 값
   *
   * 단위가 월이고 값이 1이면 한 달에 한 번 청구합니다.
   */
  val count: Int,
)


