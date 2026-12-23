/** 같은 아이디의 구독 할인이 이미 존재하는 경우 */
export type SubscriptionDiscountAlreadyExistsError = {
	type: "SUBSCRIPTION_DISCOUNT_ALREADY_EXISTS"
	message?: string
}
