import type { Unrecognized } from "../../../utils/unrecognized"
import { SubscriptionError } from "../SubscriptionError"
import type { ForbiddenError } from "../../common/ForbiddenError"
import type { InvalidRequestError } from "../../common/InvalidRequestError"
import type { SubscriptionCustomerHasNoBillingKeyError } from "../../common/SubscriptionCustomerHasNoBillingKeyError"
import type { SubscriptionInvoiceAlreadyRegeneratedError } from "../../subscription/invoice/SubscriptionInvoiceAlreadyRegeneratedError"
import type { SubscriptionInvoiceNotFoundError } from "../../subscription/invoice/SubscriptionInvoiceNotFoundError"
import type { SubscriptionInvoiceStatusNotAllowedError } from "../../subscription/invoice/SubscriptionInvoiceStatusNotAllowedError"
import type { SubscriptionNotFoundError } from "../../common/SubscriptionNotFoundError"
import type { SubscriptionProductBillingPausedError } from "../../common/SubscriptionProductBillingPausedError"
import type { SubscriptionProductNotFoundError } from "../../common/SubscriptionProductNotFoundError"
import type { SubscriptionStatusNotAllowedError } from "../../common/SubscriptionStatusNotAllowedError"
import type { UnauthorizedError } from "../../common/UnauthorizedError"
export abstract class InvoiceError extends SubscriptionError {
	declare readonly data: ForbiddenError | InvalidRequestError | SubscriptionCustomerHasNoBillingKeyError | SubscriptionInvoiceAlreadyRegeneratedError | SubscriptionInvoiceNotFoundError | SubscriptionInvoiceStatusNotAllowedError | SubscriptionNotFoundError | SubscriptionProductBillingPausedError | SubscriptionProductNotFoundError | SubscriptionStatusNotAllowedError | UnauthorizedError | { readonly type: Unrecognized }
}
