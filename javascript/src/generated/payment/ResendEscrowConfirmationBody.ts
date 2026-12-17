/** 구매확정 요청 메일 재발송 입력 정보 */
export type ResendEscrowConfirmationBody = {
	/** 상점 아이디 */
	storeId?: string
	/** 이번 발송에만 사용할 이메일 주소 */
	email?: string
}
