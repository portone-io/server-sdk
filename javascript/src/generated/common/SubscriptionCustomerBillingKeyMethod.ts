/** 구독 고객 빌링키 결제수단 */
export type SubscriptionCustomerBillingKeyMethod =
	/** 카드 */
	| "CARD"
	/** 페이팔 */
	| "PAYPAL"
	/** 간편결제 */
	| "EASY_PAY"
	| string & {}
