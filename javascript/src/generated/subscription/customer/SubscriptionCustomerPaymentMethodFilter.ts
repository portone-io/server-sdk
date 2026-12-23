/** 구독 고객 결제수단 조건 */
export type SubscriptionCustomerPaymentMethodFilter =
	/** 카드 */
	| "CARD"
	/** 페이팔 */
	| "PAYPAL"
	/** 간편결제 */
	| "EASY_PAY"
	/**
	 * 결제수단 없음
	 *
	 * 현재 빌링키가 없는 고객입니다.
	 */
	| "NONE"
	| string & {}
