import type { Unrecognized } from "../../../utils/unrecognized"
import { SubscriptionError } from "../SubscriptionError"
import type { ForbiddenError } from "../../common/ForbiddenError"
import type { InvalidRequestError } from "../../common/InvalidRequestError"
import type { SubscriptionDiscountAlreadyExistsError } from "../../subscription/discount/SubscriptionDiscountAlreadyExistsError"
import type { SubscriptionDiscountNotFoundError } from "../../common/SubscriptionDiscountNotFoundError"
import type { UnauthorizedError } from "../../common/UnauthorizedError"
export abstract class DiscountError extends SubscriptionError {
	declare readonly data: ForbiddenError | InvalidRequestError | SubscriptionDiscountAlreadyExistsError | SubscriptionDiscountNotFoundError | UnauthorizedError | { readonly type: Unrecognized }
}
