import type { Unrecognized } from "./../../utils/unrecognized"
import type { SubscriptionCustomerEasyPayCard } from "./../common/SubscriptionCustomerEasyPayCard"
import type { SubscriptionCustomerEasyPayCharge } from "./../common/SubscriptionCustomerEasyPayCharge"
import type { SubscriptionCustomerEasyPayTransfer } from "./../common/SubscriptionCustomerEasyPayTransfer"
export type SubscriptionCustomerEasyPayMethod =
	/** 카드 */
	| SubscriptionCustomerEasyPayCard
	/** 충전식 포인트 */
	| SubscriptionCustomerEasyPayCharge
	/** 계좌 */
	| SubscriptionCustomerEasyPayTransfer
	| { readonly type: Unrecognized }

export function isUnrecognizedSubscriptionCustomerEasyPayMethod(entity: SubscriptionCustomerEasyPayMethod): entity is { readonly type: Unrecognized } {
	return entity.type !== "CARD"
		&& entity.type !== "CHARGE"
		&& entity.type !== "TRANSFER"
}
