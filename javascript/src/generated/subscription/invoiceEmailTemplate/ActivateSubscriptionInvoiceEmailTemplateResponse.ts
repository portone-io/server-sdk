import type { SubscriptionInvoiceEmailTemplate } from "./../../subscription/invoiceEmailTemplate/SubscriptionInvoiceEmailTemplate"
/** 인보이스 메일 템플릿 활성화 성공 응답 */
export type ActivateSubscriptionInvoiceEmailTemplateResponse = {
	/** 반영된 인보이스 메일 템플릿 */
	invoiceEmailTemplate: SubscriptionInvoiceEmailTemplate
}
