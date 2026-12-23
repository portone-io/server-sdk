/** 상점에 같은 이름의 인보이스 메일 템플릿이 이미 있는 경우 */
export type SubscriptionInvoiceEmailTemplateNameAlreadyExistsError = {
	type: "SUBSCRIPTION_INVOICE_EMAIL_TEMPLATE_NAME_ALREADY_EXISTS"
	message?: string
}
