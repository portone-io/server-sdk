package io.portone.sdk.server.subscription.invoice

import io.portone.sdk.server.common.SubscriptionInvoice
import io.portone.sdk.server.subscription.invoice.SubscriptionInvoiceEvent
import kotlinx.serialization.Serializable

/** 구독 인보이스 조회 성공 응답 */
@Serializable
public data class GetSubscriptionInvoiceResponse(
  /** 조회된 인보이스 */
  val invoice: SubscriptionInvoice,
  /**
   * 처리내역
   *
   * 일어난 순서입니다.
   */
  val events: List<SubscriptionInvoiceEvent>,
)


