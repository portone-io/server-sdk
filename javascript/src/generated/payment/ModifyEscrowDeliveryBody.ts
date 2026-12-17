import type { EscrowDirectDeliveryInput } from "./../payment/EscrowDirectDeliveryInput"
import type { EscrowShipmentInput } from "./../payment/EscrowShipmentInput"
/** 상품별 배송 수정 입력 정보 */
export type ModifyEscrowDeliveryBody = {
	/** 상점 아이디 */
	storeId?: string
	/** 택배 정보 */
	shipment?: EscrowShipmentInput
	/** 직접 전달 정보 */
	direct?: EscrowDirectDeliveryInput
}
