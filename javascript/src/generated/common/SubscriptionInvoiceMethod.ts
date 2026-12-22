/** 구독 인보이스 결제 수단 */
export type SubscriptionInvoiceMethod =
	/** 카드 빌링키 */
	| "CARD_BILLING"
	/** 페이팔 빌링키 */
	| "PAYPAL_BILLING"
	/** 간편결제 빌링키 */
	| "EASY_PAY_BILLING"
	| string & {}
