import type { Subscription } from "./../common/Subscription"
/** 구독 조회 성공 응답 */
export type GetSubscriptionResponse = {
	/** 조회된 구독 */
	subscription: Subscription
}
