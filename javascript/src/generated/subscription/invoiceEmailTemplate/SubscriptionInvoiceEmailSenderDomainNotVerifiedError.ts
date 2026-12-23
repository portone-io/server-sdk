/** 인증된 발신 도메인이 없어 우리 회사 이메일로 보내는 인보이스 메일 템플릿을 활성 상태로 둘 수 없는 경우 */
export type SubscriptionInvoiceEmailSenderDomainNotVerifiedError = {
	type: "SUBSCRIPTION_INVOICE_EMAIL_SENDER_DOMAIN_NOT_VERIFIED"
	message?: string
}
