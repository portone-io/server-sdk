/** 구독 고객 삭제 사유 */
export type SubscriptionCustomerDeleteReason =
	/** 고객 요청 */
	| "CUSTOMER_REQUEST"
	/** 장기 미이용 */
	| "LONG_INACTIVE"
	/** 결제 실패 누적 */
	| "PAYMENT_FAILURES"
	/** 중복 등록 */
	| "DUPLICATE"
	/** 기타 */
	| "OTHER"
	| string & {}
