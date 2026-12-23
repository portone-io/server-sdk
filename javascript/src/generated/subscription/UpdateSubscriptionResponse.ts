import type { Subscription } from "./../common/Subscription"
/** 구독 수정 성공 응답 */
export type UpdateSubscriptionResponse = {
	/** 수정된 구독 */
	subscription: Subscription
}
