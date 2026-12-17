/** 택배 배송 입력 정보 */
export type EscrowShipmentInput = {
	/** PG 택배사 코드 */
	carrierCode?: string
	/** 송장번호 */
	trackingNumber?: string
	/**
	 * 발송 시각
	 * (RFC 3339 date-time)
	 */
	shippedAt?: string
}
