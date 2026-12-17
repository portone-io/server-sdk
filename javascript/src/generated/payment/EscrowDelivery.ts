import type { EscrowDirectDelivery } from "./../payment/EscrowDirectDelivery"
import type { EscrowShipment } from "./../payment/EscrowShipment"
/** 상품별 배송 정보 */
export type EscrowDelivery = {
	/** 배송 아이디 */
	id: string
	/** 에스크로 상품 아이디 */
	productId: string
	/** 배송 상태 */
	status: string
	/**
	 * 배송완료 시각
	 * (RFC 3339 date-time)
	 */
	completedAt?: string
	/**
	 * 배송 정보 제출 시각
	 * (RFC 3339 date-time)
	 */
	submittedAt?: string
	/** 택배 정보 */
	shipment?: EscrowShipment
	/** 직접 전달 정보 */
	direct?: EscrowDirectDelivery
}
