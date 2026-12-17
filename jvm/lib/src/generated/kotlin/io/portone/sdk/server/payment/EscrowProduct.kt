package io.portone.sdk.server.payment

import kotlin.String
import kotlinx.serialization.Serializable

/** 에스크로 상품 */
@Serializable
public data class EscrowProduct(
  /** 배송 등록에 사용하는 상품 아이디 */
  val id: String,
  /** 결제 요청 상품 아이디 */
  val refProductId: String,
  /** 상품명 */
  val name: String,
  /** 수량 */
  val quantity: Int,
)
