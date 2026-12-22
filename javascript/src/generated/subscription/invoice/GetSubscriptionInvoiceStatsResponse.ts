import type { Currency } from "./../../common/Currency"
import type { SubscriptionInvoiceCurrencySummary } from "./../../subscription/invoice/SubscriptionInvoiceCurrencySummary"
import type { SubscriptionInvoiceStatusCount } from "./../../subscription/invoice/SubscriptionInvoiceStatusCount"
/** 구독 인보이스 집계 조회 성공 응답 */
export type GetSubscriptionInvoiceStatsResponse = {
	/** 상태별 건수 */
	statusCounts: SubscriptionInvoiceStatusCount[]
	/** 통화별 집계 */
	currencySummaries: SubscriptionInvoiceCurrencySummary[]
	/**
	 * 상점 구독의 통화 리스트
	 *
	 * 통화 조건의 선택지로 씁니다.
	 */
	availableCurrencies: Currency[]
}
