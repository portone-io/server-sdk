/** 구독 고객 간편결제 하위 수단 */
export type SubscriptionCustomerEasyPayMethodType =
	/** 카드 */
	| "CARD"
	/** 충전식 포인트 */
	| "CHARGE"
	/** 계좌 */
	| "TRANSFER"
	| string & {}
