import type { UpdateSubscriptionInvoiceEmailTemplateBodySender } from "./../../subscription/invoiceEmailTemplate/UpdateSubscriptionInvoiceEmailTemplateBodySender"
/**
 * 메일 언어별 발신자 정보 수정 입력
 *
 * 언어마다 입력한 필드만 고칩니다. 정보가 없던 언어는 입력한 값으로 새로 만듭니다.
 */
export type UpdateSubscriptionInvoiceEmailTemplateBodySenders = {
	/**
	 * 한국어
	 *
	 * null로 지울 수 없습니다. 상호(companyName)는 필수입니다.
	 */
	koKr?: UpdateSubscriptionInvoiceEmailTemplateBodySender
	/**
	 * 영어
	 *
	 * null을 보내면 지웁니다.
	 */
	enUs?: UpdateSubscriptionInvoiceEmailTemplateBodySender
	/**
	 * 일본어
	 *
	 * null을 보내면 지웁니다.
	 */
	jaJp?: UpdateSubscriptionInvoiceEmailTemplateBodySender
}
