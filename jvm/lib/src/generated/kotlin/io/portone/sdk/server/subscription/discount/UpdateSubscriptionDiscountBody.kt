package io.portone.sdk.server.subscription.discount

import kotlin.String
import kotlinx.serialization.Serializable

/**
 * 구독 할인 수정 입력 정보
 *
 * 입력한 필드만 고칩니다. 생성할 때 필수인 필드는 null을 보내도 무시됩니다.
 */
@Serializable
internal data class UpdateSubscriptionDiscountBody(
  /**
   * 상점 아이디
   *
   * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
   */
  val storeId: String? = null,
  /** 할인명 */
  val name: String? = null,
)


