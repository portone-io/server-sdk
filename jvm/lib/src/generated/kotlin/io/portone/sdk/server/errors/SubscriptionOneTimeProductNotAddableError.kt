package io.portone.sdk.server.errors

import kotlin.Array
import kotlin.String
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** 첫 회차를 청구한 구독에 일회성 상품을 추가하려는 경우 */
@Serializable
@SerialName("SUBSCRIPTION_ONE_TIME_PRODUCT_NOT_ADDABLE")
internal data class SubscriptionOneTimeProductNotAddableError(
  override val message: String? = null,
  /** 추가할 수 없는 일회성 상품 아이디 */
  val productIds: List<String>,
) : UpdateSubscriptionError.Recognized


