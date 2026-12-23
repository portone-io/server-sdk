/** 구독 할인의 적용 대상 상품이 구독에 담겨 있지 않은 경우 */
export type SubscriptionDiscountProductsNotInSubscriptionError = {
	type: "SUBSCRIPTION_DISCOUNT_PRODUCTS_NOT_IN_SUBSCRIPTION"
	message?: string
	/** 구독에 담겨 있지 않은 상품 아이디 */
	productIds: string[]
}
