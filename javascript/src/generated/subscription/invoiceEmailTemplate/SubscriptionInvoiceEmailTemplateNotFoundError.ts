/** 요청된 인보이스 메일 템플릿이 존재하지 않는 경우 */
export type SubscriptionInvoiceEmailTemplateNotFoundError = {
	type: "SUBSCRIPTION_INVOICE_EMAIL_TEMPLATE_NOT_FOUND"
	message?: string
}
