package io.portone.sdk.server.common

import io.portone.sdk.server.common.SubscriptionInvoicePaymentFailure
import io.portone.sdk.server.common.SubscriptionInvoiceRefund
import io.portone.sdk.server.serializers.InstantSerializer
import java.time.Instant
import kotlin.String
import kotlinx.serialization.Serializable

/** 구독 인보이스 결제 정보 */
@Serializable
public data class SubscriptionInvoicePayment(
  /** 결제 건 아이디 */
  val paymentId: String,
  /** 사용한 빌링키 */
  val billingKey: String,
  /**
   * 실패 정보
   *
   * 결제에 실패한 경우에만 존재합니다.
   */
  val failure: SubscriptionInvoicePaymentFailure? = null,
  /**
   * 결제 시도 수
   *
   * 결과를 받은 결제 시도 수입니다. 시도 내역은 인보이스 단건 조회의 처리내역에 있습니다.
   */
  val attemptCount: Int,
  /** 마지막 결제 시도 시각 */
  val lastAttemptedAt: @Serializable(InstantSerializer::class) Instant? = null,
  /**
   * 환불 내역
   *
   * 환불돼도 인보이스 상태는 결제 완료 그대로입니다.
   */
  val refunds: List<SubscriptionInvoiceRefund>,
)


