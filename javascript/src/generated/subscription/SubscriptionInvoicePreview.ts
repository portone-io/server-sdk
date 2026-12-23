import type { Currency } from "./../common/Currency"
import type { SubscriptionInvoiceDiscountLine } from "./../common/SubscriptionInvoiceDiscountLine"
import type { SubscriptionInvoiceItem } from "./../common/SubscriptionInvoiceItem"
/** 다음 인보이스 미리보기 결과 */
export type SubscriptionInvoicePreview = {
	/**
	 * 청구 예정 일시
	 * (RFC 3339 date-time)
	 */
	billingAt: string
	/**
	 * 청구 회차
	 * (int32)
	 */
	sequence: number
	/** 청구 항목 */
	items: SubscriptionInvoiceItem[]
	/** 적용될 할인 내역 */
	discounts: SubscriptionInvoiceDiscountLine[]
	/** 통화 */
	currency: Currency
	/**
	 * 공급가액
	 * (int64)
	 */
	supplyAmount: number
	/**
	 * 부가세
	 * (int64)
	 */
	vatAmount: number
	/**
	 * 면세 금액
	 *
	 * 청구 총액 중 면세 금액입니다. 면세 상품이 없으면 0입니다.
	 * (int64)
	 */
	taxFreeAmount: number
	/**
	 * 청구 총액
	 * (int64)
	 */
	totalAmount: number
}
