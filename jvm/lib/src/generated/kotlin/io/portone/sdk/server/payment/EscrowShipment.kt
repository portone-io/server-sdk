package io.portone.sdk.server.payment

import io.portone.sdk.server.serializers.InstantSerializer
import java.time.Instant
import kotlin.String
import kotlinx.serialization.Serializable

/** 에스크로 택배 정보 */
@Serializable
public data class EscrowShipment(
  /** 택배사 코드 */
  val carrierCode: String,
  /** 택배사명 */
  val carrierName: String,
  /** 송장번호 */
  val trackingNumber: String,
  /** 발송 시각 */
  val shippedAt: @Serializable(InstantSerializer::class) Instant,
)
