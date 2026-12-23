package io.portone.sdk.server.subscription.product

import io.portone.sdk.server.subscription.product.SubscriptionProduct
import kotlinx.serialization.Serializable

/** 구독 상품 청구 중지 성공 응답 */
@Serializable
public data class PauseSubscriptionProductBillingResponse(
  /** 반영된 구독 상품 */
  val product: SubscriptionProduct,
)


