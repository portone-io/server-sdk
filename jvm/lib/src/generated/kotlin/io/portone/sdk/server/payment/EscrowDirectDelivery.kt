package io.portone.sdk.server.payment

import kotlin.String
import kotlinx.serialization.Serializable

/** 직접 전달 정보 */
@Serializable
public data class EscrowDirectDelivery(
  /** 수령인 */
  val receiverName: String,
  /** 구매자와의 관계 */
  val receiverRelation: String,
)
