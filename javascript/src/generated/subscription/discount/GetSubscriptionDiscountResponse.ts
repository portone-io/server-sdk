import type { SubscriptionDiscount } from "./../../subscription/discount/SubscriptionDiscount"
/** 구독 할인 조회 성공 응답 */
export type GetSubscriptionDiscountResponse = {
	/** 조회된 구독 할인 */
	discount: SubscriptionDiscount
}
