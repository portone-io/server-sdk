/** 지정한 상품 항목에만 적용 */
export type SubscriptionDiscountAppliesToProducts = {
	/** 구독 할인 적용 범위 */
	type: "PRODUCTS"
	/** 적용 대상 상품 아이디 */
	productIds: string[]
}
