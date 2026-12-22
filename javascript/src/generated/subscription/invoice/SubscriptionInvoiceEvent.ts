import type { SubscriptionInvoiceEventDetail } from "./../../subscription/invoice/SubscriptionInvoiceEventDetail"
/**
 * 구독 인보이스 처리내역
 *
 * 인보이스 상태가 바뀐 순간의 기록입니다. 쌓이기만 합니다.
 */
export type SubscriptionInvoiceEvent = {
	/** 처리내역 아이디 */
	id: string
	/**
	 * 일어난 시각
	 * (RFC 3339 date-time)
	 */
	occurredAt: string
	/** 내용 */
	detail: SubscriptionInvoiceEventDetail
}
