/**
 * 인보이스 메일 발신자 정보
 *
 * 메일 본문 하단에 표시됩니다. 이메일은 회신 주소로도 씁니다.
 */
export type SubscriptionInvoiceEmailSender = {
	/** 상호 */
	companyName?: string
	/** 사업자등록번호 */
	businessRegistrationNumber?: string
	/** 주소 */
	address?: string
	/** 이메일 */
	email?: string
	/** 웹사이트 주소 */
	websiteUrl?: string
	/** 전화번호 */
	phoneNumber?: string
}
