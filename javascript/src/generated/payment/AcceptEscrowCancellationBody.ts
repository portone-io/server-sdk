/** 에스크로 취소 요청 수락 입력 정보 */
export type AcceptEscrowCancellationBody = {
	/** 상점 아이디 */
	storeId?: string
	/** 재시도할 때도 같은 값을 사용하는 멱등키 */
	idempotencyKey: string
	/** 취소 사유 */
	reason?: string
}
