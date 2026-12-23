package io.portone.sdk.server.common

import kotlin.Array
import kotlin.String
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** 지정한 상품 항목에만 적용 */
@Serializable
@SerialName("PRODUCTS")
public data class SubscriptionDiscountAppliesToProducts(
  /** 적용 대상 상품 아이디 */
  val productIds: List<String>,
) : SubscriptionDiscountAppliesTo.Recognized


