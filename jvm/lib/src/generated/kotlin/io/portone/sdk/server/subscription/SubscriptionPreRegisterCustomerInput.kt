package io.portone.sdk.server.subscription

import io.portone.sdk.server.common.Map_String
import kotlin.String
import kotlinx.serialization.Serializable

/** 함께 등록할 구독 고객 정보 */
@Serializable
public data class SubscriptionPreRegisterCustomerInput(
  /**
   * 고객 아이디
   *
   * 미입력 시 새 고객으로 등록하고 아이디를 자동 생성합니다. 입력한 아이디의 고객이 있으면 그 고객을 갱신합니다.
   */
  val id: String? = null,
  /**
   * 고객명
   *
   * 신규 고객이면 필수입니다.
   */
  val name: String? = null,
  /** 이메일 */
  val email: String? = null,
  /** 휴대폰 번호 */
  val phoneNumber: String? = null,
  /** 사업자등록번호 */
  val businessRegistrationNumber: String? = null,
  /**
   * 사용자 정의 데이터
   *
   * 입력한 값으로 전체를 교체합니다.
   */
  val metadata: Map_String? = null,
  /**
   * 메모
   *
   * 고객사 내부 메모입니다.
   */
  val memo: String? = null,
)


