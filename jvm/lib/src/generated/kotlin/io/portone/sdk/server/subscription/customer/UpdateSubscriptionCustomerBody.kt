package io.portone.sdk.server.subscription.customer

import io.portone.sdk.server.common.Map_String
import kotlin.String
import kotlinx.serialization.Serializable

/**
 * 구독 고객 정보 수정 입력 정보
 *
 * 입력한 필드만 고칩니다. 생성할 때 필수인 필드는 null을 보내도 무시됩니다.
 */
@Serializable
internal data class UpdateSubscriptionCustomerBody(
  /**
   * 상점 아이디
   *
   * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
   */
  val storeId: String? = null,
  /**
   * 고객명
   *
   * null을 보내도 무시됩니다.
   */
  val name: String? = null,
  /**
   * 이메일
   *
   * 변경은 다음 인보이스 메일부터 반영됩니다. null을 보내면 지웁니다.
   */
  val email: String? = null,
  /**
   * 휴대폰 번호
   *
   * null을 보내면 지웁니다.
   */
  val phoneNumber: String? = null,
  /**
   * 사업자등록번호
   *
   * null을 보내면 지웁니다.
   */
  val businessRegistrationNumber: String? = null,
  /**
   * 사용자 정의 데이터
   *
   * 입력한 값으로 전체를 교체합니다. null을 보내도 무시됩니다.
   */
  val metadata: Map_String? = null,
  /**
   * 메모
   *
   * 고객사 내부 메모입니다. null을 보내면 지웁니다.
   */
  val memo: String? = null,
)


