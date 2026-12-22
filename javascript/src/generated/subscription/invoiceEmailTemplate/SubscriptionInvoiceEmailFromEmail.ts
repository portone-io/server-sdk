import type { Unrecognized } from "./../../../utils/unrecognized"
import type { SubscriptionInvoiceEmailFromEmailCompany } from "./../../subscription/invoiceEmailTemplate/SubscriptionInvoiceEmailFromEmailCompany"
import type { SubscriptionInvoiceEmailFromEmailPortone } from "./../../subscription/invoiceEmailTemplate/SubscriptionInvoiceEmailFromEmailPortone"
export type SubscriptionInvoiceEmailFromEmail =
	/** 우리 회사 이메일 */
	| SubscriptionInvoiceEmailFromEmailCompany
	/** 포트원 이메일 */
	| SubscriptionInvoiceEmailFromEmailPortone
	| { readonly type: Unrecognized }

export function isUnrecognizedSubscriptionInvoiceEmailFromEmail(entity: SubscriptionInvoiceEmailFromEmail): entity is { readonly type: Unrecognized } {
	return entity.type !== "COMPANY"
		&& entity.type !== "PORTONE"
}
