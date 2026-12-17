/** 에스크로 택배 정보 */
export type EscrowShipment = {
	/** 택배사 코드 */
	carrierCode: string
	/** 택배사명 */
	carrierName: string
	/** 송장번호 */
	trackingNumber: string
	/**
	 * 발송 시각
	 * (RFC 3339 date-time)
	 */
	shippedAt: string
}
