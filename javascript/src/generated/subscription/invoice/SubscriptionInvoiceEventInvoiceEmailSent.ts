import type { SubscriptionInvoiceEmailEventType } from "./../../common/SubscriptionInvoiceEmailEventType"
/**
 * 인보이스 메일 발송
 *
 * 처리내역 시각은 보낸 시각입니다.
 */
export type SubscriptionInvoiceEventInvoiceEmailSent = {
	/** 구독 인보이스 처리내역 내용 */
	type: "INVOICE_EMAIL_SENT"
	/** 메일 유형 */
	emailType: SubscriptionInvoiceEmailEventType
	/**
	 * 받는 이메일 주소
	 *
	 * 보낸 뒤 고객 정보가 바뀌어도 보낸 때의 주소입니다.
	 */
	toAddress: string
}
