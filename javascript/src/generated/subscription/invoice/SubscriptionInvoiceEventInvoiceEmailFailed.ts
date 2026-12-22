import type { SubscriptionInvoiceEmailEventType } from "./../../common/SubscriptionInvoiceEmailEventType"
import type { SubscriptionInvoiceEmailFailureReason } from "./../../subscription/invoice/SubscriptionInvoiceEmailFailureReason"
/**
 * 인보이스 메일 발송 실패
 *
 * 여러 번 다시 시도했지만 보내지 못했습니다. 처리내역 시각은 발송을 멈춘 시각입니다.
 */
export type SubscriptionInvoiceEventInvoiceEmailFailed = {
	/** 구독 인보이스 처리내역 내용 */
	type: "INVOICE_EMAIL_FAILED"
	/** 메일 유형 */
	emailType: SubscriptionInvoiceEmailEventType
	/** 받는 이메일 주소 */
	toAddress: string
	/** 실패 사유 */
	reason: SubscriptionInvoiceEmailFailureReason
}
