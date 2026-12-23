import type { Unrecognized } from "./../../utils/unrecognized"
import type { SubscriptionDiscountAppliesToProducts } from "./../common/SubscriptionDiscountAppliesToProducts"
import type { SubscriptionDiscountAppliesToSubscription } from "./../common/SubscriptionDiscountAppliesToSubscription"
export type SubscriptionDiscountAppliesTo =
	/** 지정한 상품 항목에만 적용 */
	| SubscriptionDiscountAppliesToProducts
	/** 인보이스 전체에 적용 */
	| SubscriptionDiscountAppliesToSubscription
	| { readonly type: Unrecognized }

export function isUnrecognizedSubscriptionDiscountAppliesTo(entity: SubscriptionDiscountAppliesTo): entity is { readonly type: Unrecognized } {
	return entity.type !== "PRODUCTS"
		&& entity.type !== "SUBSCRIPTION"
}
