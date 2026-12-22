import type { SubscriptionInvoiceEmailEventType } from "./../../common/SubscriptionInvoiceEmailEventType"
import type { SubscriptionInvoiceEmailFromEmail } from "./../../subscription/invoiceEmailTemplate/SubscriptionInvoiceEmailFromEmail"
import type { SubscriptionInvoiceEmailSenders } from "./../../subscription/invoiceEmailTemplate/SubscriptionInvoiceEmailSenders"
/**
 * 인보이스 메일 템플릿
 *
 * 상점에 여러 개 둘 수 있고 활성 템플릿은 상점당 하나입니다. 활성 템플릿이 없으면 인보이스 메일을 보내지 않습니다.
 */
export type SubscriptionInvoiceEmailTemplate = {
	/** 템플릿 아이디 */
	id: string
	/** 템플릿 이름 */
	name: string
	/**
	 * 로고 이미지 주소
	 *
	 * 메일 상단에 표시하는 로고 이미지 주소입니다.
	 */
	logoImageUrl?: string
	/** 발신자 정보 */
	senders: SubscriptionInvoiceEmailSenders
	/** 발신 이메일 */
	fromEmail: SubscriptionInvoiceEmailFromEmail
	/** 보낼 메일 유형 */
	events: SubscriptionInvoiceEmailEventType[]
	/** 활성 여부 */
	isActive: boolean
	/**
	 * 생성 시각
	 * (RFC 3339 date-time)
	 */
	createdAt: string
	/**
	 * 수정 시각
	 * (RFC 3339 date-time)
	 */
	updatedAt: string
}
