/** 등록된 상품으로 청구 */
export type SubscriptionInvoiceItemFormProduct = {
	/** 수동 청구 항목 입력 */
	type: "PRODUCT"
	/** 상품 아이디 */
	productId: string
	/**
	 * 수량
	 * (int32)
	 */
	quantity: number
}
