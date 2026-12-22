/** 구독 인보이스 생성 경로 */
export type SubscriptionInvoiceSource =
	/** 청구 주기에 따라 자동 생성 */
	| "AUTO"
	/** 수동 청구로 생성 */
	| "MANUAL"
	| string & {}
