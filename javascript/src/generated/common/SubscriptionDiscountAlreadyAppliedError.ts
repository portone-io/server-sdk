/** 같은 구독 할인이 이미 붙어 있는 경우 */
export type SubscriptionDiscountAlreadyAppliedError = {
	type: "SUBSCRIPTION_DISCOUNT_ALREADY_APPLIED"
	message?: string
}
