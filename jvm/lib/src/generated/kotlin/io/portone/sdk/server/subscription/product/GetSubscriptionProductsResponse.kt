package io.portone.sdk.server.subscription.product

import io.portone.sdk.server.common.PageInfo
import io.portone.sdk.server.subscription.product.SubscriptionProduct
import io.portone.sdk.server.subscription.product.SubscriptionProductPricingTypeCount
import kotlinx.serialization.Serializable

/** 구독 상품 다건 조회 성공 응답 */
@Serializable
public data class GetSubscriptionProductsResponse(
  /** 조회된 구독 상품 리스트 */
  val items: List<SubscriptionProduct>,
  /** 페이지 정보 */
  val page: PageInfo,
  /**
   * 과금 유형별 상품 수
   *
   * 과금 유형 리스트 조건만 제외한 나머지 조건에 맞는 상품을 과금 유형별로 센 값입니다.
   */
  val pricingTypeCounts: List<SubscriptionProductPricingTypeCount>,
)


