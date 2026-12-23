import type { Unrecognized } from "./../../../utils/unrecognized"
import type { SubscriptionInvoiceItemFormCustom } from "./../../subscription/invoice/SubscriptionInvoiceItemFormCustom"
import type { SubscriptionInvoiceItemFormProduct } from "./../../subscription/invoice/SubscriptionInvoiceItemFormProduct"
export type SubscriptionInvoiceItemForm =
	/** 임의 항목으로 청구 */
	| SubscriptionInvoiceItemFormCustom
	/** 등록된 상품으로 청구 */
	| SubscriptionInvoiceItemFormProduct
	| { readonly type: Unrecognized }

export function isUnrecognizedSubscriptionInvoiceItemForm(entity: SubscriptionInvoiceItemForm): entity is { readonly type: Unrecognized } {
	return entity.type !== "CUSTOM"
		&& entity.type !== "PRODUCT"
}
