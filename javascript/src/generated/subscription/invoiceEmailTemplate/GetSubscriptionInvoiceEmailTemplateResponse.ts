import type { SubscriptionInvoiceEmailTemplate } from "./../../subscription/invoiceEmailTemplate/SubscriptionInvoiceEmailTemplate"
/** 인보이스 메일 템플릿 조회 성공 응답 */
export type GetSubscriptionInvoiceEmailTemplateResponse = {
	/** 조회된 인보이스 메일 템플릿 */
	invoiceEmailTemplate: SubscriptionInvoiceEmailTemplate
}
