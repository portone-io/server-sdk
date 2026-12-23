package io.portone.sdk.server.subscription.product

import io.portone.sdk.server.common.Map_String
import io.portone.sdk.server.common.PageInput
import io.portone.sdk.server.common.SortOrder
import io.portone.sdk.server.common.SubscriptionProductTaxType
import io.portone.sdk.server.subscription.product.SubscriptionProductPricingType
import io.portone.sdk.server.subscription.product.SubscriptionProductSortBy
import kotlin.String
import kotlinx.serialization.Serializable

/** 구독 상품 다건 조회 입력 정보 */
@Serializable
internal data class GetSubscriptionProductsBody(
  /**
   * 상점 아이디
   *
   * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
   */
  val storeId: String? = null,
  /** 페이지 정보 */
  val page: PageInput,
  /**
   * 보관한 상품 포함 여부
   *
   * 미입력이거나 true면 보관한 상품도 포함해 조회하고, false면 보관하지 않은 상품만 조회합니다.
   */
  val archived: Boolean? = null,
  /**
   * 보관한 상품만 조회 여부
   *
   * true면 보관한 상품만 조회하며, 보관한 상품 포함 여부 입력은 무시합니다.
   */
  val archivedOnly: Boolean? = null,
  /**
   * 과금 유형 리스트
   *
   * 미입력 시 모든 과금 유형을 조회합니다.
   */
  val pricingTypes: List<SubscriptionProductPricingType>? = null,
  /**
   * 과세 구분 리스트
   *
   * 미입력 시 모든 과세 구분을 조회합니다.
   */
  val taxTypes: List<SubscriptionProductTaxType>? = null,
  /**
   * 청구 중지 여부
   *
   * true면 청구가 중지된 상품만, false면 청구 중인 상품만 조회합니다. 미입력 시 모두 조회합니다.
   */
  val billingPaused: Boolean? = null,
  /**
   * 사용자 정의 데이터
   *
   * 입력한 key-value가 모두 일치하는 상품만 조회합니다.
   */
  val metadata: Map_String? = null,
  /**
   * 정렬 기준
   *
   * 미입력 시 생성 일시입니다. 값이 같은 상품은 생성 일시 내림차순으로 정렬합니다.
   */
  val sortBy: SubscriptionProductSortBy? = null,
  /**
   * 정렬 방향
   *
   * 미입력 시 내림차순입니다.
   */
  val sortOrder: SortOrder? = null,
)


