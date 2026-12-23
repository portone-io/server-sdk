import type { SubscriptionDiscountAppliesTo } from "./../common/SubscriptionDiscountAppliesTo"
import type { SubscriptionDiscountDuration } from "./../common/SubscriptionDiscountDuration"
/** 구독에 붙일 할인 */
export type SubscriptionDiscountApplication = {
	/** 할인 아이디 */
	discountId: string
	/** 적용 범위 */
	appliesTo: SubscriptionDiscountAppliesTo
	/** 지속 방식 */
	duration: SubscriptionDiscountDuration
}
