/** 구독 인보이스 조회 기준 시점 */
export type SubscriptionInvoiceTimestampType =
	/** 청구 일시 */
	| "BILLING_AT"
	/** 생성 일시 */
	| "CREATED_AT"
	/** 결제 일시 */
	| "PAID_AT"
	| string & {}
