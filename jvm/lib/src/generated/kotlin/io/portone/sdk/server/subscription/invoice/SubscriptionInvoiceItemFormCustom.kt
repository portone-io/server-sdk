package io.portone.sdk.server.subscription.invoice

import kotlin.String
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** 임의 항목으로 청구 */
@Serializable
@SerialName("CUSTOM")
public data class SubscriptionInvoiceItemFormCustom(
  /** 항목명 */
  val name: String,
  /** 단가 */
  val unitPrice: Long,
  /** 수량 */
  override val quantity: Int,
) : SubscriptionInvoiceItemForm.Recognized


