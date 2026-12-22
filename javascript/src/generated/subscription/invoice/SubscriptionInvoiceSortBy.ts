/** 구독 인보이스 정렬 기준 */
export type SubscriptionInvoiceSortBy =
	/** 청구 일시 */
	| "BILLING_AT"
	/** 생성 일시 */
	| "CREATED_AT"
	/** 결제 일시 */
	| "PAID_AT"
	/** 청구 총액 */
	| "TOTAL_AMOUNT"
	/**
	 * 마지막 결제 시도 일시
	 *
	 * 결제를 시도한 적 없는 인보이스는 뒤로 갑니다.
	 */
	| "LAST_ATTEMPTED_AT"
	| string & {}
