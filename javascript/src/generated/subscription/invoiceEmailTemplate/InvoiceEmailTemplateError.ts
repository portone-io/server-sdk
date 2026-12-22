import type { Unrecognized } from "../../../utils/unrecognized"
import { SubscriptionError } from "../SubscriptionError"
import type { ForbiddenError } from "../../common/ForbiddenError"
import type { InvalidRequestError } from "../../common/InvalidRequestError"
import type { SubscriptionInvoiceEmailSenderDomainNotVerifiedError } from "../../subscription/invoiceEmailTemplate/SubscriptionInvoiceEmailSenderDomainNotVerifiedError"
import type { SubscriptionInvoiceEmailTemplateActiveError } from "../../subscription/invoiceEmailTemplate/SubscriptionInvoiceEmailTemplateActiveError"
import type { SubscriptionInvoiceEmailTemplateNameAlreadyExistsError } from "../../subscription/invoiceEmailTemplate/SubscriptionInvoiceEmailTemplateNameAlreadyExistsError"
import type { SubscriptionInvoiceEmailTemplateNotFoundError } from "../../subscription/invoiceEmailTemplate/SubscriptionInvoiceEmailTemplateNotFoundError"
import type { UnauthorizedError } from "../../common/UnauthorizedError"
export abstract class InvoiceEmailTemplateError extends SubscriptionError {
	declare readonly data: ForbiddenError | InvalidRequestError | SubscriptionInvoiceEmailSenderDomainNotVerifiedError | SubscriptionInvoiceEmailTemplateActiveError | SubscriptionInvoiceEmailTemplateNameAlreadyExistsError | SubscriptionInvoiceEmailTemplateNotFoundError | UnauthorizedError | { readonly type: Unrecognized }
}
