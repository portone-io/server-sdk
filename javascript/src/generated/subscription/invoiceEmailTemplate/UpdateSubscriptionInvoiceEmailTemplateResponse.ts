import type { SubscriptionInvoiceEmailTemplate } from "./../../subscription/invoiceEmailTemplate/SubscriptionInvoiceEmailTemplate"
/** 인보이스 메일 템플릿 수정 성공 응답 */
export type UpdateSubscriptionInvoiceEmailTemplateResponse = {
	/** 수정된 인보이스 메일 템플릿 */
	invoiceEmailTemplate: SubscriptionInvoiceEmailTemplate
}
