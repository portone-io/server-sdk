package io.portone.sdk.server.subscription.invoice

import io.portone.sdk.server.serializers.InstantSerializer
import io.portone.sdk.server.subscription.invoice.SubscriptionInvoiceEventDetail
import java.time.Instant
import kotlin.String
import kotlinx.serialization.Serializable

/**
 * 구독 인보이스 처리내역
 *
 * 인보이스 상태가 바뀐 순간의 기록입니다. 쌓이기만 합니다.
 */
@Serializable
public data class SubscriptionInvoiceEvent(
  /** 처리내역 아이디 */
  val id: String,
  /** 일어난 시각 */
  val occurredAt: @Serializable(InstantSerializer::class) Instant,
  /** 내용 */
  val detail: SubscriptionInvoiceEventDetail,
)


