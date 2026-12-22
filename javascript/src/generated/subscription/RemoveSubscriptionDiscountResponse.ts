import type { Subscription } from "./../common/Subscription"
/** 구독 할인 제거 성공 응답 */
export type RemoveSubscriptionDiscountResponse = {
	/** 반영된 구독 */
	subscription: Subscription
}
