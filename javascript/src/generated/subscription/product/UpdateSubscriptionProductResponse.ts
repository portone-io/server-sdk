import type { SubscriptionProduct } from "./../../subscription/product/SubscriptionProduct"
/** 구독 상품 수정 성공 응답 */
export type UpdateSubscriptionProductResponse = {
	/** 수정된 구독 상품 */
	product: SubscriptionProduct
}
