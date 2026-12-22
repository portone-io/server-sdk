package io.portone.sdk.server.common

import kotlin.String
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** 계좌 */
@Serializable
@SerialName("TRANSFER")
public data class SubscriptionCustomerEasyPayTransfer(
  /**
   * 은행 이름
   *
   * 이름을 알 수 없는 은행이면 없습니다.
   */
  val bankName: String? = null,
) : SubscriptionCustomerEasyPayMethod.Recognized


