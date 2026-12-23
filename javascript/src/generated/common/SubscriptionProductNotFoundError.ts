/** 요청된 구독 상품이 존재하지 않는 경우 */
export type SubscriptionProductNotFoundError = {
	type: "SUBSCRIPTION_PRODUCT_NOT_FOUND"
	message?: string
}
