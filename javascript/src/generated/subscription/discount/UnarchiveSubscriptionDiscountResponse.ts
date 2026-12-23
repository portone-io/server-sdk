import type { SubscriptionDiscount } from "./../../subscription/discount/SubscriptionDiscount"
/** 구독 할인 보관 해제 성공 응답 */
export type UnarchiveSubscriptionDiscountResponse = {
	/** 반영된 구독 할인 */
	discount: SubscriptionDiscount
}
