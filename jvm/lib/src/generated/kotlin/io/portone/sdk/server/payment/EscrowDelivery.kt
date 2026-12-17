package io.portone.sdk.server.payment

import io.portone.sdk.server.payment.EscrowDirectDelivery
import io.portone.sdk.server.payment.EscrowShipment
import io.portone.sdk.server.serializers.InstantSerializer
import java.time.Instant
import kotlin.String
import kotlinx.serialization.Serializable

/** 상품별 배송 정보 */
@Serializable
public data class EscrowDelivery(
  /** 배송 아이디 */
  val id: String,
  /** 에스크로 상품 아이디 */
  val productId: String,
  /** 배송 상태 */
  val status: String,
  /** 배송완료 시각 */
  val completedAt: @Serializable(InstantSerializer::class) Instant? = null,
  /** 배송 정보 제출 시각 */
  val submittedAt: @Serializable(InstantSerializer::class) Instant? = null,
  /** 택배 정보 */
  val shipment: EscrowShipment? = null,
  /** 직접 전달 정보 */
  val direct: EscrowDirectDelivery? = null,
)
