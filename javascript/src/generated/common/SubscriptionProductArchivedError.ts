/** 구독 상품이 보관되어 수정할 수 없는 경우 */
export type SubscriptionProductArchivedError = {
	type: "SUBSCRIPTION_PRODUCT_ARCHIVED"
	message?: string
}
