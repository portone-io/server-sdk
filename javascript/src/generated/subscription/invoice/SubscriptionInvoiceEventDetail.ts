import type { Unrecognized } from "./../../../utils/unrecognized"
import type { SubscriptionInvoiceEventCanceled } from "./../../subscription/invoice/SubscriptionInvoiceEventCanceled"
import type { SubscriptionInvoiceEventInvoiceEmailFailed } from "./../../subscription/invoice/SubscriptionInvoiceEventInvoiceEmailFailed"
import type { SubscriptionInvoiceEventInvoiceEmailSent } from "./../../subscription/invoice/SubscriptionInvoiceEventInvoiceEmailSent"
import type { SubscriptionInvoiceEventPaymentFailed } from "./../../subscription/invoice/SubscriptionInvoiceEventPaymentFailed"
import type { SubscriptionInvoiceEventPaymentMethodChanged } from "./../../subscription/invoice/SubscriptionInvoiceEventPaymentMethodChanged"
import type { SubscriptionInvoiceEventPaymentRefunded } from "./../../subscription/invoice/SubscriptionInvoiceEventPaymentRefunded"
import type { SubscriptionInvoiceEventPaymentSucceeded } from "./../../subscription/invoice/SubscriptionInvoiceEventPaymentSucceeded"
import type { SubscriptionInvoiceEventSettledManually } from "./../../subscription/invoice/SubscriptionInvoiceEventSettledManually"
import type { SubscriptionInvoiceEventZeroAmountPaid } from "./../../subscription/invoice/SubscriptionInvoiceEventZeroAmountPaid"
export type SubscriptionInvoiceEventDetail =
	/** 청구 취소 */
	| SubscriptionInvoiceEventCanceled
	/** 인보이스 메일 발송 실패 */
	| SubscriptionInvoiceEventInvoiceEmailFailed
	/** 인보이스 메일 발송 */
	| SubscriptionInvoiceEventInvoiceEmailSent
	/** 결제 실패 */
	| SubscriptionInvoiceEventPaymentFailed
	/** 결제 수단 변경 */
	| SubscriptionInvoiceEventPaymentMethodChanged
	/** 결제 환불 */
	| SubscriptionInvoiceEventPaymentRefunded
	/** 결제 승인 */
	| SubscriptionInvoiceEventPaymentSucceeded
	/** 수동 완납 */
	| SubscriptionInvoiceEventSettledManually
	/** 0원 완납 */
	| SubscriptionInvoiceEventZeroAmountPaid
	| { readonly type: Unrecognized }

export function isUnrecognizedSubscriptionInvoiceEventDetail(entity: SubscriptionInvoiceEventDetail): entity is { readonly type: Unrecognized } {
	return entity.type !== "CANCELED"
		&& entity.type !== "INVOICE_EMAIL_FAILED"
		&& entity.type !== "INVOICE_EMAIL_SENT"
		&& entity.type !== "PAYMENT_FAILED"
		&& entity.type !== "PAYMENT_METHOD_CHANGED"
		&& entity.type !== "PAYMENT_REFUNDED"
		&& entity.type !== "PAYMENT_SUCCEEDED"
		&& entity.type !== "SETTLED_MANUALLY"
		&& entity.type !== "ZERO_AMOUNT_PAID"
}
