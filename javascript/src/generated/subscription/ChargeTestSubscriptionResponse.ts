import type { Subscription } from "./../common/Subscription"
import type { SubscriptionInvoice } from "./../common/SubscriptionInvoice"
/** 테스트 구독 즉시 청구 성공 응답 */
export type ChargeTestSubscriptionResponse = {
	/** 청구 뒤의 구독 */
	subscription: Subscription
	/**
	 * 이번에 청구한 인보이스
	 *
	 * 청구 일시는 그 회차의 원래 청구 예정 일시라 결제 일시보다 늦을 수 있습니다.
	 */
	invoice: SubscriptionInvoice
}
