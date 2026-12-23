/** 구독 상품 과금 유형 */
export type SubscriptionProductPricingType =
	/** 정기 과금 */
	| "RECURRING"
	/** 일회성 과금 */
	| "ONE_TIME"
	| string & {}
