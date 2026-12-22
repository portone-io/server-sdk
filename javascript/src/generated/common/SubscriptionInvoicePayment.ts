import type { SubscriptionInvoicePaymentFailure } from "./../common/SubscriptionInvoicePaymentFailure"
import type { SubscriptionInvoiceRefund } from "./../common/SubscriptionInvoiceRefund"
/** 구독 인보이스 결제 정보 */
export type SubscriptionInvoicePayment = {
	/** 결제 건 아이디 */
	paymentId: string
	/** 사용한 빌링키 */
	billingKey: string
	/**
	 * 실패 정보
	 *
	 * 결제에 실패한 경우에만 존재합니다.
	 */
	failure?: SubscriptionInvoicePaymentFailure
	/**
	 * 결제 시도 수
	 *
	 * 결과를 받은 결제 시도 수입니다. 시도 내역은 인보이스 단건 조회의 처리내역에 있습니다.
	 * (int32)
	 */
	attemptCount: number
	/**
	 * 마지막 결제 시도 시각
	 * (RFC 3339 date-time)
	 */
	lastAttemptedAt?: string
	/**
	 * 환불 내역
	 *
	 * 환불돼도 인보이스 상태는 결제 완료 그대로입니다.
	 */
	refunds: SubscriptionInvoiceRefund[]
}
