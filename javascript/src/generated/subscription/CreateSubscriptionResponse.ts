import type { Subscription } from "./../common/Subscription"
import type { SubscriptionInvoice } from "./../common/SubscriptionInvoice"
/** 구독 생성 성공 응답 */
export type CreateSubscriptionResponse = {
	/** 생성된 구독 */
	subscription: Subscription
	/**
	 * 첫 인보이스
	 *
	 * 청구 시작일이 오늘이면 즉시 결제된 첫 인보이스가 함께 내려갑니다. 결제가 실패해도 요청은 성공하고 구독은 첫 회차 미수납 상태가 됩니다.
	 */
	firstInvoice?: SubscriptionInvoice
}
