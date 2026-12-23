import type { SubscriptionInvoiceMethod } from "./../../common/SubscriptionInvoiceMethod"
/**
 * 결제 수단 변경
 *
 * 실패한 채로 있는 동안 고객 빌링키가 바뀌었습니다. 다음 재시도는 이 수단으로 나갑니다.
 */
export type SubscriptionInvoiceEventPaymentMethodChanged = {
	/** 구독 인보이스 처리내역 내용 */
	type: "PAYMENT_METHOD_CHANGED"
	/** 바뀐 결제 수단 */
	method: SubscriptionInvoiceMethod
}
