/** 구독 할인의 통화가 구독의 통화와 다른 경우 */
export type SubscriptionDiscountCurrencyMismatchError = {
	type: "SUBSCRIPTION_DISCOUNT_CURRENCY_MISMATCH"
	message?: string
}
