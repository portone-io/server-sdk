import type { SubscriptionStatus } from "./../common/SubscriptionStatus"
/** 현재 구독 상태에서 허용되지 않는 요청인 경우 */
export type SubscriptionStatusNotAllowedError = {
	type: "SUBSCRIPTION_STATUS_NOT_ALLOWED"
	message?: string
	/** 현재 구독 상태 */
	status: SubscriptionStatus
}
