/** 요청된 구독 할인이 존재하지 않는 경우 */
export type SubscriptionDiscountNotFoundError = {
	type: "SUBSCRIPTION_DISCOUNT_NOT_FOUND"
	message?: string
}
