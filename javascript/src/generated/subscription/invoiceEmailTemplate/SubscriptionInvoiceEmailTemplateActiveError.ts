/** 활성 인보이스 메일 템플릿이라 삭제할 수 없는 경우 */
export type SubscriptionInvoiceEmailTemplateActiveError = {
	type: "SUBSCRIPTION_INVOICE_EMAIL_TEMPLATE_ACTIVE"
	message?: string
}
