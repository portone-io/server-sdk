package io.portone.sdk.server.subscription.customer

import io.portone.sdk.server.common.Map_String
import io.portone.sdk.server.subscription.customer.SubscriptionCustomerCreateSubscriptionInput
import kotlin.String
import kotlinx.serialization.Serializable

/** 구독 고객 등록 입력 정보 */
@Serializable
internal data class CreateSubscriptionCustomerBody(
  /**
   * 상점 아이디
   *
   * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
   */
  val storeId: String? = null,
  /**
   * 고객 아이디
   *
   * 미입력 시 새 고객으로 등록하고 아이디를 자동 생성합니다. 입력한 아이디의 고객이 있으면 그 고객을 갱신하고, createOnly가 true면 갱신하지 않고 실패합니다.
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
   * 등록할 빌링키
   *
   * 해당 상점에서 발급된 카드·페이팔·간편결제 빌링키여야 합니다. 미입력 시 결제수단 없이 고객만 등록하며, 기존 고객이면 빌링키를 바꾸지 않습니다. 구독을 함께 만들려면 필수입니다.
   */
  val billingKey: String? = null,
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
  /**
   * 함께 만들 구독
   *
   * 입력하면 고객 등록과 구독 생성을 한 번에 처리합니다. 구독 생성이 실패하면 고객도 만들지 않습니다.
   */
  val subscription: SubscriptionCustomerCreateSubscriptionInput? = null,
  /**
   * 신규 등록 전용 여부
   *
   * true면 새 고객만 등록합니다. 입력한 아이디의 고객이 이미 있으면 갱신하지 않고 실패합니다. 미입력 시 false입니다.
   */
  val createOnly: Boolean? = null,
)


