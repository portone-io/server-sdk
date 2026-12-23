/**
 * 구독 고객 결제 구분
 *
 * 처음 등록한 빌링키의 채널 유형입니다.
 */
export type SubscriptionCustomerModeFilter =
	/** 실 채널 */
	| "LIVE"
	/** 테스트 채널 */
	| "TEST"
	/**
	 * 미정
	 *
	 * 빌링키를 등록한 적이 없어 아직 정해지지 않은 고객입니다.
	 */
	| "UNDECIDED"
	| string & {}
