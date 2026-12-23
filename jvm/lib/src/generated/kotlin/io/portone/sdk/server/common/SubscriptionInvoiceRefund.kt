package io.portone.sdk.server.common

import io.portone.sdk.server.serializers.InstantSerializer
import java.time.Instant
import kotlin.String
import kotlinx.serialization.Serializable

/**
 * 구독 인보이스 환불
 *
 * 결제 건이 결제취소 API·콘솔로 취소된 한 건입니다. 부분 취소마다 한 건씩 쌓입니다.
 */
@Serializable
public data class SubscriptionInvoiceRefund(
  /** 취소 아이디 */
  val cancellationId: String,
  /** 환불 금액 */
  val amount: Long,
  /** 환불 시각 */
  val refundedAt: @Serializable(InstantSerializer::class) Instant,
  /** 취소 사유 */
  val reason: String? = null,
)


