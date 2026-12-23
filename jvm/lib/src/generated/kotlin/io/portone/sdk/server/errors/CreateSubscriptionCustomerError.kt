package io.portone.sdk.server.errors

import kotlin.String
import kotlinx.serialization.KSerializer
import kotlinx.serialization.Serializable
import kotlinx.serialization.json.JsonClassDiscriminator
import kotlinx.serialization.json.JsonContentPolymorphicSerializer
import kotlinx.serialization.json.JsonElement
import kotlinx.serialization.json.contentOrNull
import kotlinx.serialization.json.jsonObject
import kotlinx.serialization.json.jsonPrimitive

@Serializable(CreateSubscriptionCustomerErrorSerializer::class)
internal sealed interface CreateSubscriptionCustomerError {
  @Serializable
  @JsonClassDiscriminator("type")
  /** 현재 SDK 버전에서 처리 가능한 응답을 나타냅니다. */
  public sealed interface Recognized : CreateSubscriptionCustomerError {
    public val message: String?
  }
  /** 현재 SDK 버전에서 알 수 없는 응답을 나타냅니다. */
  @Serializable
  public data object Unrecognized : CreateSubscriptionCustomerError
}


internal object CreateSubscriptionCustomerErrorSerializer : JsonContentPolymorphicSerializer<CreateSubscriptionCustomerError>(CreateSubscriptionCustomerError::class) {
  override fun selectDeserializer(element: JsonElement): KSerializer<out CreateSubscriptionCustomerError> =
    when (element.jsonObject["type"]?.jsonPrimitive?.contentOrNull) {
      "FORBIDDEN" -> ForbiddenError.serializer()
      "INVALID_REQUEST" -> InvalidRequestError.serializer()
      "SUBSCRIPTION_ALREADY_EXISTS" -> SubscriptionAlreadyExistsError.serializer()
      "SUBSCRIPTION_BILLING_KEY_ALREADY_REGISTERED" -> SubscriptionBillingKeyAlreadyRegisteredError.serializer()
      "SUBSCRIPTION_BILLING_KEY_MODE_MISMATCH" -> SubscriptionBillingKeyModeMismatchError.serializer()
      "SUBSCRIPTION_BILLING_KEY_NOT_FOUND" -> SubscriptionBillingKeyNotFoundError.serializer()
      "SUBSCRIPTION_CURRENCY_MISMATCH" -> SubscriptionCurrencyMismatchError.serializer()
      "SUBSCRIPTION_CUSTOMER_ALREADY_EXISTS" -> SubscriptionCustomerAlreadyExistsError.serializer()
      "SUBSCRIPTION_CUSTOMER_EMAIL_REQUIRED" -> SubscriptionCustomerEmailRequiredError.serializer()
      "SUBSCRIPTION_CUSTOMER_HAS_NO_BILLING_KEY" -> SubscriptionCustomerHasNoBillingKeyError.serializer()
      "SUBSCRIPTION_CUSTOMER_NOT_FOUND" -> SubscriptionCustomerNotFoundError.serializer()
      "SUBSCRIPTION_DISCOUNT_ALREADY_APPLIED" -> SubscriptionDiscountAlreadyAppliedError.serializer()
      "SUBSCRIPTION_DISCOUNT_ARCHIVED" -> SubscriptionDiscountArchivedError.serializer()
      "SUBSCRIPTION_DISCOUNT_CURRENCY_MISMATCH" -> SubscriptionDiscountCurrencyMismatchError.serializer()
      "SUBSCRIPTION_DISCOUNT_NOT_FOUND" -> SubscriptionDiscountNotFoundError.serializer()
      "SUBSCRIPTION_DISCOUNT_PRODUCTS_NOT_IN_SUBSCRIPTION" -> SubscriptionDiscountProductsNotInSubscriptionError.serializer()
      "SUBSCRIPTION_DISCOUNT_REDEEM_BY_PASSED" -> SubscriptionDiscountRedeemByPassedError.serializer()
      "SUBSCRIPTION_INTERVAL_MISMATCH" -> SubscriptionIntervalMismatchError.serializer()
      "SUBSCRIPTION_PRODUCT_ARCHIVED" -> SubscriptionProductArchivedError.serializer()
      "SUBSCRIPTION_PRODUCT_BILLING_PAUSED" -> SubscriptionProductBillingPausedError.serializer()
      "SUBSCRIPTION_PRODUCT_NOT_FOUND" -> SubscriptionProductNotFoundError.serializer()
      "UNAUTHORIZED" -> UnauthorizedError.serializer()
      else -> CreateSubscriptionCustomerError.Unrecognized.serializer()
    }
}
