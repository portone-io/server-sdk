/** 구독 상품의 청구가 중지된 경우 */
export type SubscriptionProductBillingPausedError = {
	type: "SUBSCRIPTION_PRODUCT_BILLING_PAUSED"
	message?: string
	/** 청구가 중지된 상품 아이디 */
	productIds: string[]
}
