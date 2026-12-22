package io.portone.sdk.server.subscription

import io.portone.sdk.server.common.Subscription
import io.portone.sdk.server.common.SubscriptionInvoice
import kotlinx.serialization.Serializable

/** 구독 생성 성공 응답 */
@Serializable
public data class CreateSubscriptionResponse(
  /** 생성된 구독 */
  val subscription: Subscription,
  /**
   * 첫 인보이스
   *
   * 청구 시작일이 오늘이면 즉시 결제된 첫 인보이스가 함께 내려갑니다. 결제가 실패해도 요청은 성공하고 구독은 첫 회차 미수납 상태가 됩니다.
   */
  val firstInvoice: SubscriptionInvoice? = null,
)


