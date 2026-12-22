/** 구독 종료 사유 */
export type SubscriptionEndReason =
	/** 해지 */
	| "CANCELED"
	/** 일회성 상품 소진 */
	| "ONE_TIME_EXHAUSTED"
	/** 종료일 도달 */
	| "END_DATE_REACHED"
	| string & {}
