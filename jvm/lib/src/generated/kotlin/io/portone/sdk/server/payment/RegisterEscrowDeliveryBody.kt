package io.portone.sdk.server.payment

import io.portone.sdk.server.payment.EscrowDirectDeliveryInput
import io.portone.sdk.server.payment.EscrowShipmentInput
import kotlin.String
import kotlinx.serialization.Serializable

/** 상품별 배송 등록 입력 정보 */
@Serializable
internal data class RegisterEscrowDeliveryBody(
  /** 상점 아이디 */
  val storeId: String? = null,
  /** 에스크로 거래 조회 결과의 상품 아이디 */
  val productId: String,
  /** 택배 정보 */
  val shipment: EscrowShipmentInput? = null,
  /** 직접 전달 정보 */
  val direct: EscrowDirectDeliveryInput? = null,
)
