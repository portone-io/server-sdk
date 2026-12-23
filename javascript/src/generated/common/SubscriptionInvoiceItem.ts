import type { SubscriptionProductTaxType } from "./../common/SubscriptionProductTaxType"
/** 구독 인보이스 항목 */
export type SubscriptionInvoiceItem = {
	/**
	 * 상품 아이디
	 *
	 * 수동 청구로 추가한 임의 항목에는 없습니다.
	 */
	productId?: string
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
	/**
	 * 항목 금액
	 *
	 * 단가와 수량을 곱한 금액입니다.
	 * (int64)
	 */
	amount: number
	/**
	 * 과세 구분
	 *
	 * 인보이스 발행 시점 상품의 과세 구분입니다. 수동 청구로 추가한 임의 항목은 과세입니다.
	 */
	taxType: SubscriptionProductTaxType
}
