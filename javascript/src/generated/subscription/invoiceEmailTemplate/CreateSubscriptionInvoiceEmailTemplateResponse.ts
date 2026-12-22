import type { SubscriptionInvoiceEmailTemplate } from "./../../subscription/invoiceEmailTemplate/SubscriptionInvoiceEmailTemplate"
/** 인보이스 메일 템플릿 생성 성공 응답 */
export type CreateSubscriptionInvoiceEmailTemplateResponse = {
	/** 생성된 인보이스 메일 템플릿 */
	invoiceEmailTemplate: SubscriptionInvoiceEmailTemplate
}
