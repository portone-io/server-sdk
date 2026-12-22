package io.portone.sdk.server.common

import io.portone.sdk.server.common.EasyPayProvider
import io.portone.sdk.server.common.SubscriptionCustomerCard
import io.portone.sdk.server.common.SubscriptionCustomerEasyPayMethod
import io.portone.sdk.server.common.SubscriptionCustomerEasyPayMethodType
import kotlin.String
import kotlinx.serialization.Serializable

/** 구독 고객 간편결제 정보 */
@Serializable
public data class SubscriptionCustomerEasyPay(
  /**
   * 간편결제사
   *
   * 알 수 없는 간편결제사면 없습니다.
   */
  val provider: EasyPayProvider? = null,
  /**
   * 간편결제 수단
   *
   * 결제사가 간편결제 수단을 주지 않았으면 없습니다.
   */
  val method: SubscriptionCustomerEasyPayMethod? = null,
  /**
   * 하위 결제수단
   *
   * 결제사가 하위 수단을 주지 않았으면 없습니다.
   */
  val methodType: SubscriptionCustomerEasyPayMethodType? = null,
  /**
   * 카드
   *
   * 하위 수단이 카드이고 결제사가 카드 정보를 준 경우에만 있습니다.
   */
  val card: SubscriptionCustomerCard? = null,
  /**
   * 은행 이름
   *
   * 하위 수단이 계좌이고 은행 이름을 아는 경우에만 있습니다.
   */
  val bankName: String? = null,
)


