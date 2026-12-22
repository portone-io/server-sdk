import type { Subscription } from "./../common/Subscription"
/** 구독 일시중지 성공 응답 */
export type PauseSubscriptionResponse = {
	/** 반영된 구독 */
	subscription: Subscription
}
