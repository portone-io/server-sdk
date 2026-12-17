package io.portone.sdk.server.payment

import io.portone.sdk.server.serializers.InstantSerializer
import java.time.Instant
import kotlin.String
import kotlinx.serialization.Serializable

/** 직접 전달 입력 정보 */
@Serializable
public data class EscrowDirectDeliveryInput(
  /** 수령 시각 */
  val receivedAt: @Serializable(InstantSerializer::class) Instant,
  /** 수령인 */
  val receiverName: String,
  /** 구매자와의 관계 */
  val receiverRelation: String? = null,
)
