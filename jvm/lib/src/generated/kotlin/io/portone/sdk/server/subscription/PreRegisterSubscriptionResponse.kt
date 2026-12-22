package io.portone.sdk.server.subscription

import io.portone.sdk.server.common.Subscription
import io.portone.sdk.server.common.SubscriptionCustomer
import kotlin.String
import kotlinx.serialization.Serializable

/** 구독 사전 등록 성공 응답 */
@Serializable
public data class PreRegisterSubscriptionResponse(
  /** 사전 등록된 구독 */
  val subscription: Subscription,
  /** 구독 고객 */
  val customer: SubscriptionCustomer,
  /**
   * 구독 등록 비밀값
   *
   * 구독 등록 결제창을 열 때 subscriptionId와 함께 넘깁니다. 이 응답에서만 받을 수 있고 다시 조회할 수 없으니, 결제 페이지 응답 본문으로 브라우저에 전달해 주세요. URL에 넣지 마세요.
   */
  val registrationSecret: String,
)


