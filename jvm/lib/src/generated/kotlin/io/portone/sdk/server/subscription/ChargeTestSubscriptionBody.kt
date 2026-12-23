package io.portone.sdk.server.subscription

import kotlin.String
import kotlinx.serialization.Serializable

/** 테스트 구독 즉시 청구 입력 정보 */
@Serializable
internal data class ChargeTestSubscriptionBody(
  /**
   * 상점 아이디
   *
   * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
   */
  val storeId: String? = null,
  /**
   * 실패 시뮬레이션 여부
   *
   * true면 결제사에 요청하지 않고 결제 실패로 처리합니다. 실패 웹훅과 미완료 상태를 시험할 때 씁니다.
   */
  val simulateFailure: Boolean? = null,
)


