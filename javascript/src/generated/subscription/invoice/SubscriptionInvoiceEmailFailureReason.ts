/** 인보이스 메일 발송 실패 사유 */
export type SubscriptionInvoiceEmailFailureReason =
	/**
	 * 발신 도메인 인증 실패
	 *
	 * 고객사가 인증한 발신 도메인 주소를 메일 발송 서버가 거절했습니다. 도메인의 DNS 설정을 확인해 주세요.
	 */
	| "SENDER_DOMAIN_NOT_VERIFIED"
	/**
	 * 발송 실패
	 *
	 * 메일 발송 서버 오류로 보내지 못했습니다.
	 */
	| "SEND_FAILED"
	/**
	 * 내부 오류
	 *
	 * 메일을 만드는 중 포트원 내부 오류로 보내지 못했습니다.
	 */
	| "INTERNAL_ERROR"
	| string & {}
