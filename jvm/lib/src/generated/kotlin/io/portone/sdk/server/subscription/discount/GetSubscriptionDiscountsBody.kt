package io.portone.sdk.server.subscription.discount

import io.portone.sdk.server.common.PageInput
import kotlin.String
import kotlinx.serialization.Serializable

/** 구독 할인 다건 조회 입력 정보 */
@Serializable
internal data class GetSubscriptionDiscountsBody(
  /**
   * 상점 아이디
   *
   * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
   */
  val storeId: String? = null,
  /** 페이지 정보 */
  val page: PageInput,
  /**
   * 보관한 할인 포함 여부
   *
   * 미입력이거나 true면 보관한 할인도 포함해 조회하고, false면 보관하지 않은 할인만 조회합니다.
   */
  val archived: Boolean? = null,
)


