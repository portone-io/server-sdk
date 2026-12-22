import type { SubscriptionProduct } from "./../../subscription/product/SubscriptionProduct"
/** 구독 상품 조회 성공 응답 */
export type GetSubscriptionProductResponse = {
	/** 조회된 구독 상품 */
	product: SubscriptionProduct
}
