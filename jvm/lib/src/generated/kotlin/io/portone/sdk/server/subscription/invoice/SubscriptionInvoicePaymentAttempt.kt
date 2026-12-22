package io.portone.sdk.server.subscription.invoice

import io.portone.sdk.server.common.SubscriptionInvoiceMethod
import io.portone.sdk.server.subscription.invoice.SubscriptionInvoicePaymentTrigger
import kotlin.String
import kotlinx.serialization.Serializable

/** 구독 인보이스 결제 시도 */
@Serializable
public data class SubscriptionInvoicePaymentAttempt(
  /**
   * 시도 순번
   *
   * 인보이스 안에서 1부터 셉니다.
   */
  val sequence: Int,
  /** 시도 계기 */
  val trigger: SubscriptionInvoicePaymentTrigger,
  /** 결제 수단 */
  val method: SubscriptionInvoiceMethod? = null,
  /**
   * 포트원 거래 아이디
   *
   * 조회에 실패했거나 거래가 만들어지기 전에 거절된 실패면 없습니다.
   */
  val txId: String? = null,
  /** 결제사 거래 아이디 */
  val pgTxId: String? = null,
)


