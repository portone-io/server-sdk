/**
 * 인보이스 메일 발신자 정보 수정 입력
 *
 * 입력한 필드만 고칩니다. null을 보내면 그 필드를 지웁니다.
 */
export type UpdateSubscriptionInvoiceEmailTemplateBodySender = {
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
