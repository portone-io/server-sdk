import type { Unrecognized } from "./../../utils/unrecognized"
import type { SubscriptionDiscountDurationCycles } from "./../common/SubscriptionDiscountDurationCycles"
import type { SubscriptionDiscountDurationForever } from "./../common/SubscriptionDiscountDurationForever"
import type { SubscriptionDiscountDurationOnce } from "./../common/SubscriptionDiscountDurationOnce"
export type SubscriptionDiscountDuration =
	/** 지정한 회차만큼 적용 */
	| SubscriptionDiscountDurationCycles
	/** 소진 없이 계속 적용 */
	| SubscriptionDiscountDurationForever
	/** 한 회차만 적용 */
	| SubscriptionDiscountDurationOnce
	| { readonly type: Unrecognized }

export function isUnrecognizedSubscriptionDiscountDuration(entity: SubscriptionDiscountDuration): entity is { readonly type: Unrecognized } {
	return entity.type !== "CYCLES"
		&& entity.type !== "FOREVER"
		&& entity.type !== "ONCE"
}
