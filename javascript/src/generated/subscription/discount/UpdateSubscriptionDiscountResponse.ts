import type { SubscriptionDiscount } from "./../../subscription/discount/SubscriptionDiscount"
/** 구독 할인 수정 성공 응답 */
export type UpdateSubscriptionDiscountResponse = {
	/** 수정된 구독 할인 */
	discount: SubscriptionDiscount
}
