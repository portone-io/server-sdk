package io.portone.sdk.server.subscription.invoice

import kotlin.String
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** 등록된 상품으로 청구 */
@Serializable
@SerialName("PRODUCT")
public data class SubscriptionInvoiceItemFormProduct(
  /** 상품 아이디 */
  val productId: String,
  /** 수량 */
  override val quantity: Int,
) : SubscriptionInvoiceItemForm.Recognized


