/** 구독 정렬 기준 */
export type SubscriptionSortBy =
	/** 생성 일시 */
	| "CREATED_AT"
	/** 결제 시작일 */
	| "BILL_START_DATE"
	/** 다음 청구 일시 */
	| "NEXT_BILLING_AT"
	| string & {}
