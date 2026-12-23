package io.portone.sdk.server.subscription.product

import io.portone.sdk.server.subscription.product.SubscriptionProduct
import kotlinx.serialization.Serializable

/** 구독 상품 수정 성공 응답 */
@Serializable
public data class UpdateSubscriptionProductResponse(
  /** 수정된 구독 상품 */
  val product: SubscriptionProduct,
)


