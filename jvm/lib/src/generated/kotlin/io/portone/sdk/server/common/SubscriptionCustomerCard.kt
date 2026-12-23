package io.portone.sdk.server.common

import kotlin.String
import kotlinx.serialization.Serializable

/** 구독 고객 카드 정보 */
@Serializable
public data class SubscriptionCustomerCard(
  /** 카드사 이름 */
  val issuerName: String? = null,
  /**
   * 카드 번호
   *
   * 결제사가 준 마스킹된 번호입니다.
   */
  val number: String? = null,
)


