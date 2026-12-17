package io.portone.sdk.server.payment

import io.portone.sdk.server.serializers.InstantSerializer
import java.time.Instant
import kotlin.String
import kotlinx.serialization.Serializable

/** 택배 배송 입력 정보 */
@Serializable
public data class EscrowShipmentInput(
  /** PG 택배사 코드 */
  val carrierCode: String? = null,
  /** 송장번호 */
  val trackingNumber: String? = null,
  /** 발송 시각 */
  val shippedAt: @Serializable(InstantSerializer::class) Instant? = null,
)
