import type { SubscriptionDiscountUsage } from "./../common/SubscriptionDiscountUsage"
/** 구독에 붙은 할인 조회 성공 응답 */
export type GetSubscriptionDiscountUsagesResponse = {
	/** 붙어 있는 할인 */
	items: SubscriptionDiscountUsage[]
}
