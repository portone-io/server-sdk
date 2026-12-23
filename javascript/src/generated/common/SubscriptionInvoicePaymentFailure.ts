import type { SubscriptionInvoicePaymentFailureReason } from "./../common/SubscriptionInvoicePaymentFailureReason"
import type { SubscriptionInvoicePaymentFailureType } from "./../common/SubscriptionInvoicePaymentFailureType"
/** 구독 인보이스 결제 실패 정보 */
export type SubscriptionInvoicePaymentFailure = {
	/** 실패 유형 */
	type: SubscriptionInvoicePaymentFailureType
	/**
	 * 결제사 오류 코드
	 *
	 * 결제사가 거절한 경우에만 존재합니다.
	 */
	pgCode?: string
	/**
	 * 결제사 오류 메시지
	 *
	 * 결제사가 거절한 경우에만 존재합니다.
	 */
	pgMessage?: string
	/**
	 * 실패 사유
	 *
	 * 결제 요청이 검증에서 거절되는 등 사유 문장이 있는 경우에만 존재합니다.
	 */
	message?: string
	/**
	 * 실패 사유 분류
	 *
	 * 결제사가 거절한 경우에만 존재합니다.
	 */
	reason?: SubscriptionInvoicePaymentFailureReason
}
