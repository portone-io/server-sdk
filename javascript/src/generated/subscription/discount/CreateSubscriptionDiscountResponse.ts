import type { SubscriptionDiscount } from "./../../subscription/discount/SubscriptionDiscount"
/** 구독 할인 생성 성공 응답 */
export type CreateSubscriptionDiscountResponse = {
	/** 생성된 구독 할인 */
	discount: SubscriptionDiscount
}
