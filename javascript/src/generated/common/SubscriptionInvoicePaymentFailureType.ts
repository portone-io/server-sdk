/** 구독 인보이스 결제 실패 유형 */
export type SubscriptionInvoicePaymentFailureType =
	/** 결제사 거절 */
	| "PG_PROVIDER"
	/** 빌링키 없음 */
	| "BILLING_KEY_NOT_FOUND"
	/** 삭제된 빌링키 */
	| "BILLING_KEY_ALREADY_DELETED"
	/** 채널 없음 */
	| "CHANNEL_NOT_FOUND"
	/** 결제 시도 횟수 초과 */
	| "MAX_TRANSACTION_COUNT_REACHED"
	/** 잘못된 결제 요청 */
	| "INVALID_REQUEST"
	/** 포트원 내부 오류 */
	| "PORTONE_ERROR"
	| string & {}
