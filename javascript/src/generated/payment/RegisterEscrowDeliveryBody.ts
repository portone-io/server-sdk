import type { EscrowDirectDeliveryInput } from "./../payment/EscrowDirectDeliveryInput"
import type { EscrowShipmentInput } from "./../payment/EscrowShipmentInput"
/** 상품별 배송 등록 입력 정보 */
export type RegisterEscrowDeliveryBody = {
	/** 상점 아이디 */
	storeId?: string
	/** 에스크로 거래 조회 결과의 상품 아이디 */
	productId: string
	/** 택배 정보 */
	shipment?: EscrowShipmentInput
	/** 직접 전달 정보 */
	direct?: EscrowDirectDeliveryInput
}
