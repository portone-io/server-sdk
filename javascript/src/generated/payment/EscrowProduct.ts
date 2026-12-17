/** 에스크로 상품 */
export type EscrowProduct = {
	/** 배송 등록에 사용하는 상품 아이디 */
	id: string
	/** 결제 요청 상품 아이디 */
	refProductId: string
	/** 상품명 */
	name: string
	/**
	 * 수량
	 * (int32)
	 */
	quantity: number
}
