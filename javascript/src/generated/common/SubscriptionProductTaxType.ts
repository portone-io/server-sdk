/** 구독 상품 과세 구분 */
export type SubscriptionProductTaxType =
	/**
	 * 과세
	 *
	 * 부가세를 포함해 청구합니다.
	 */
	| "TAXABLE"
	/**
	 * 면세
	 *
	 * 이 상품의 금액은 부가세 없이 면세 금액으로 청구합니다.
	 */
	| "TAX_FREE"
	| string & {}
