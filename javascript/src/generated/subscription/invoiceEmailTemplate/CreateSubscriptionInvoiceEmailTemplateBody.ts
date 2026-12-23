import type { SubscriptionInvoiceEmailEventType } from "./../../common/SubscriptionInvoiceEmailEventType"
import type { SubscriptionInvoiceEmailFromEmail } from "./../../subscription/invoiceEmailTemplate/SubscriptionInvoiceEmailFromEmail"
import type { SubscriptionInvoiceEmailSenders } from "./../../subscription/invoiceEmailTemplate/SubscriptionInvoiceEmailSenders"
/** 인보이스 메일 템플릿 생성 입력 정보 */
export type CreateSubscriptionInvoiceEmailTemplateBody = {
	/**
	 * 상점 아이디
	 *
	 * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
	 */
	storeId?: string
	/** 템플릿 이름 */
	name: string
	/**
	 * 로고 이미지 주소
	 *
	 * 메일 상단에 표시할 로고 이미지 주소입니다. 인증 없이 열리는 https 주소를 입력해 주세요. 가로 100px, 세로 24px 영역에 비율을 유지해 표시됩니다.
	 */
	logoImageUrl?: string
	/** 발신자 정보 */
	senders: SubscriptionInvoiceEmailSenders
	/** 발신 이메일 */
	fromEmail: SubscriptionInvoiceEmailFromEmail
	/** 보낼 메일 유형 */
	events: SubscriptionInvoiceEmailEventType[]
}
