/**
 * 우리 회사 이메일
 *
 * 상점이 인증한 발신 도메인에 localPart를 붙인 주소로 보냅니다. 인증한 도메인이 없으면 이 발신 이메일을 쓰는 템플릿을 활성화할 수 없고, 활성화한 뒤 도메인이 없어지면 메일을 보내지 않습니다.
 */
export type SubscriptionInvoiceEmailFromEmailCompany = {
	/** 인보이스 메일 발신 이메일 */
	type: "COMPANY"
	/**
	 * 이메일 주소의 @ 앞부분
	 *
	 * 64자 이하의 영문, 숫자, _, +, -로 입력하고 마침표(.)는 그 사이에만 쓸 수 있습니다.
	 */
	localPart: string
}
