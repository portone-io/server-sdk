/** 인보이스 메일 유형 */
export type SubscriptionInvoiceEmailEventType =
	/** 결제 완료 */
	| "PAID"
	/** 환불 */
	| "REFUNDED"
	| string & {}
