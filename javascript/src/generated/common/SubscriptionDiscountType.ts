/** 구독 할인 유형 */
export type SubscriptionDiscountType =
	/** 정률 할인 */
	| "PERCENT"
	/** 정액 할인 */
	| "AMOUNT"
	| string & {}
