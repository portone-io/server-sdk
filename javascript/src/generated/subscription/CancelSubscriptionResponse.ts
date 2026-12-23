import type { Subscription } from "./../common/Subscription"
/** 구독 해지 성공 응답 */
export type CancelSubscriptionResponse = {
	/** 반영된 구독 */
	subscription: Subscription
}
