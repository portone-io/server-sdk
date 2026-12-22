/** 구독 할인 사용 상태 */
export type SubscriptionDiscountUsageStatus =
	/** 적용 중 */
	| "ACTIVE"
	/** 회차 소진 */
	| "EXHAUSTED"
	/** 제거됨 */
	| "REMOVED"
	| string & {}
