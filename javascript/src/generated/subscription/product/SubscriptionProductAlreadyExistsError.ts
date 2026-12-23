/** 같은 아이디의 구독 상품이 이미 존재하는 경우 */
export type SubscriptionProductAlreadyExistsError = {
	type: "SUBSCRIPTION_PRODUCT_ALREADY_EXISTS"
	message?: string
}
