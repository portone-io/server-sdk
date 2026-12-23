package io.portone.sdk.server.subscription

import io.portone.sdk.server.common.Subscription
import io.portone.sdk.server.common.SubscriptionInvoice
import kotlinx.serialization.Serializable

/** 테스트 구독 즉시 청구 성공 응답 */
@Serializable
public data class ChargeTestSubscriptionResponse(
  /** 청구 뒤의 구독 */
  val subscription: Subscription,
  /**
   * 이번에 청구한 인보이스
   *
   * 청구 일시는 그 회차의 원래 청구 예정 일시라 결제 일시보다 늦을 수 있습니다.
   */
  val invoice: SubscriptionInvoice,
)


