package io.portone.sdk.server.payment

import io.portone.sdk.server.payment.EscrowProduct
import io.portone.sdk.server.serializers.InstantSerializer
import java.time.Instant
import kotlin.Array
import kotlin.String
import kotlinx.serialization.Serializable

/** 에스크로 거래 상세 */
@Serializable
public data class EscrowDetails(
  /** 에스크로 거래 아이디 */
  val id: String,
  /** 거래 상태 */
  val status: String,
  /** 거래 개설 시각 */
  val openedAt: @Serializable(InstantSerializer::class) Instant,
  /** 구매확정 유형 */
  val confirmType: String? = null,
  /** 구매확정 시각 */
  val confirmedAt: @Serializable(InstantSerializer::class) Instant? = null,
  /** 취소 유형 */
  val cancelType: String? = null,
  /** 취소 시각 */
  val canceledAt: @Serializable(InstantSerializer::class) Instant? = null,
  /** 취소 요청 시각 */
  val cancelRequestedAt: @Serializable(InstantSerializer::class) Instant? = null,
  /** 에스크로 상품 목록 */
  val products: List<EscrowProduct>,
  /** 배송 아이디 목록 */
  val deliveryIds: List<String>,
)
