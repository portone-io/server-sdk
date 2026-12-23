/** 구독 인보이스 결제 시도 계기 */
export type SubscriptionInvoicePaymentTrigger =
	/** 발행 직후 자동 결제 */
	| "ISSUE"
	/**
	 * 재시도
	 *
	 * 고객사의 재시도와 구독 재등록 뒤 재결제입니다.
	 */
	| "RETRY"
	/** 구독 등록 결제창 결제 */
	| "REGISTRATION"
	| string & {}
