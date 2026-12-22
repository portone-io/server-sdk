import type { SubscriptionProduct } from "./../../subscription/product/SubscriptionProduct"
/** 구독 상품 생성 성공 응답 */
export type CreateSubscriptionProductResponse = {
	/** 생성된 구독 상품 */
	product: SubscriptionProduct
}
