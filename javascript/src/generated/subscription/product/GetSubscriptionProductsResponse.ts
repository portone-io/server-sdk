import type { PageInfo } from "./../../common/PageInfo"
import type { SubscriptionProduct } from "./../../subscription/product/SubscriptionProduct"
import type { SubscriptionProductPricingTypeCount } from "./../../subscription/product/SubscriptionProductPricingTypeCount"
/** 구독 상품 다건 조회 성공 응답 */
export type GetSubscriptionProductsResponse = {
	/** 조회된 구독 상품 리스트 */
	items: SubscriptionProduct[]
	/** 페이지 정보 */
	page: PageInfo
	/**
	 * 과금 유형별 상품 수
	 *
	 * 과금 유형 리스트 조건만 제외한 나머지 조건에 맞는 상품을 과금 유형별로 센 값입니다.
	 */
	pricingTypeCounts: SubscriptionProductPricingTypeCount[]
}
