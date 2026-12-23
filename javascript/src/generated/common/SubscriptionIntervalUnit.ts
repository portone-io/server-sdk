/** 구독 주기 단위 */
export type SubscriptionIntervalUnit =
	/** 일 */
	| "DAY"
	/** 주 */
	| "WEEK"
	/** 월 */
	| "MONTH"
	/** 년 */
	| "YEAR"
	| string & {}
