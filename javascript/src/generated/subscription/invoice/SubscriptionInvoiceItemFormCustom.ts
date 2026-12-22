/** 임의 항목으로 청구 */
export type SubscriptionInvoiceItemFormCustom = {
	/** 수동 청구 항목 입력 */
	type: "CUSTOM"
	/** 항목명 */
	name: string
	/**
	 * 단가
	 * (int64)
	 */
	unitPrice: number
	/**
	 * 수량
	 * (int32)
	 */
	quantity: number
}
