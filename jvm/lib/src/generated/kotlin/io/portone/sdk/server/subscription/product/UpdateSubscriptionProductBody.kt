package io.portone.sdk.server.subscription.product

import io.portone.sdk.server.common.Map_String
import io.portone.sdk.server.common.SubscriptionProductTaxType
import kotlin.String
import kotlinx.serialization.Serializable

/**
 * 구독 상품 수정 입력 정보
 *
 * 입력한 필드만 고칩니다. 생성할 때 필수인 필드는 null을 보내도 무시됩니다.
 */
@Serializable
internal data class UpdateSubscriptionProductBody(
  /**
   * 상점 아이디
   *
   * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
   */
  val storeId: String? = null,
  /** 상품명 */
  val name: String? = null,
  /**
   * 상품 설명
   *
   * null을 보내면 지웁니다.
   */
  val description: String? = null,
  /** 상품 가격 */
  val amount: Long? = null,
  /**
   * 과세 구분
   *
   * 변경하면 이후에 생성되는 인보이스부터 반영됩니다.
   */
  val taxType: SubscriptionProductTaxType? = null,
  /**
   * 사용자 정의 데이터
   *
   * 입력한 값으로 전체를 교체합니다. null을 보내도 무시됩니다.
   */
  val metadata: Map_String? = null,
)


