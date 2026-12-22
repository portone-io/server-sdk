import type { Unrecognized } from "../../../utils/unrecognized"
import { SubscriptionError } from "../SubscriptionError"
import type { ForbiddenError } from "../../common/ForbiddenError"
import type { InvalidRequestError } from "../../common/InvalidRequestError"
import type { SubscriptionProductAlreadyExistsError } from "../../subscription/product/SubscriptionProductAlreadyExistsError"
import type { SubscriptionProductArchivedError } from "../../common/SubscriptionProductArchivedError"
import type { SubscriptionProductNotFoundError } from "../../common/SubscriptionProductNotFoundError"
import type { UnauthorizedError } from "../../common/UnauthorizedError"
export abstract class ProductError extends SubscriptionError {
	declare readonly data: ForbiddenError | InvalidRequestError | SubscriptionProductAlreadyExistsError | SubscriptionProductArchivedError | SubscriptionProductNotFoundError | UnauthorizedError | { readonly type: Unrecognized }
}
