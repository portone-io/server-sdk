import type { Currency } from "./../../common/Currency"
/** 구독 인보이스 통화별 집계 */
export type SubscriptionInvoiceCurrencySummary = {
	/** 통화 */
	currency: Currency
	/**
	 * 건수
	 * (int64)
	 */
	count: number
	/**
	 * 청구 총액 합
	 * (int64)
	 */
	totalAmount: number
	/**
	 * 결제 금액 합
	 *
	 * 결제 완료·수동 완납 인보이스의 금액 합입니다.
	 * (int64)
	 */
	paidAmount: number
}
