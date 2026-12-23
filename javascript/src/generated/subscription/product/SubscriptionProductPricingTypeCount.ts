import type { SubscriptionProductPricingType } from "./../../subscription/product/SubscriptionProductPricingType"
/** 구독 상품 과금 유형별 건수 */
export type SubscriptionProductPricingTypeCount = {
	/** 과금 유형 */
	pricingType: SubscriptionProductPricingType
	/**
	 * 상품 수
	 * (int64)
	 */
	count: number
}
