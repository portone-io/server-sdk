/** 구독 고객 모드 */
export type SubscriptionCustomerMode =
	/** 실 채널 */
	| "LIVE"
	/** 테스트 채널 */
	| "TEST"
	| string & {}
