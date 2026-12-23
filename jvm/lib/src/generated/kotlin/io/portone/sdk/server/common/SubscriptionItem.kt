package io.portone.sdk.server.common

import kotlin.String
import kotlinx.serialization.Serializable

/** 구독 항목 */
@Serializable
public data class SubscriptionItem(
  /** 상품 아이디 */
  val productId: String,
  /** 수량 */
  val quantity: Int,
)


