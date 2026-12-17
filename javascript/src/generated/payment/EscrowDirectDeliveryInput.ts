/** 직접 전달 입력 정보 */
export type EscrowDirectDeliveryInput = {
	/**
	 * 수령 시각
	 * (RFC 3339 date-time)
	 */
	receivedAt: string
	/** 수령인 */
	receiverName: string
	/** 구매자와의 관계 */
	receiverRelation?: string
}
