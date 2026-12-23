import type { Subscription } from "./../common/Subscription"
/** 구독 재개 성공 응답 */
export type ResumeSubscriptionResponse = {
	/** 반영된 구독 */
	subscription: Subscription
}
