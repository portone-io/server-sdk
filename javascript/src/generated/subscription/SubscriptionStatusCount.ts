import type { SubscriptionStatus } from "./../common/SubscriptionStatus"
/** 구독 상태별 건수 */
export type SubscriptionStatusCount = {
	/** 구독 상태 */
	status: SubscriptionStatus
	/**
	 * 건수
	 * (int64)
	 */
	count: number
}
