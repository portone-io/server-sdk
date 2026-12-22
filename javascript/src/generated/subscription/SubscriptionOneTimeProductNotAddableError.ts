/** 첫 회차를 청구한 구독에 일회성 상품을 추가하려는 경우 */
export type SubscriptionOneTimeProductNotAddableError = {
	type: "SUBSCRIPTION_ONE_TIME_PRODUCT_NOT_ADDABLE"
	message?: string
	/** 추가할 수 없는 일회성 상품 아이디 */
	productIds: string[]
}
