import type { SubscriptionInvoice } from "./../../common/SubscriptionInvoice"
import type { SubscriptionInvoiceEvent } from "./../../subscription/invoice/SubscriptionInvoiceEvent"
/** 구독 인보이스 조회 성공 응답 */
export type GetSubscriptionInvoiceResponse = {
	/** 조회된 인보이스 */
	invoice: SubscriptionInvoice
	/**
	 * 처리내역
	 *
	 * 일어난 순서입니다.
	 */
	events: SubscriptionInvoiceEvent[]
}
