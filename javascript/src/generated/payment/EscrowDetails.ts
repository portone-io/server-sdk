import type { EscrowProduct } from "./../payment/EscrowProduct"
/** 에스크로 거래 상세 */
export type EscrowDetails = {
	/** 에스크로 거래 아이디 */
	id: string
	/** 거래 상태 */
	status: string
	/**
	 * 거래 개설 시각
	 * (RFC 3339 date-time)
	 */
	openedAt: string
	/** 구매확정 유형 */
	confirmType?: string
	/**
	 * 구매확정 시각
	 * (RFC 3339 date-time)
	 */
	confirmedAt?: string
	/** 취소 유형 */
	cancelType?: string
	/**
	 * 취소 시각
	 * (RFC 3339 date-time)
	 */
	canceledAt?: string
	/**
	 * 취소 요청 시각
	 * (RFC 3339 date-time)
	 */
	cancelRequestedAt?: string
	/** 에스크로 상품 목록 */
	products: EscrowProduct[]
	/** 배송 아이디 목록 */
	deliveryIds: string[]
}
