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

@Serializable(UpdateSubscriptionErrorSerializer::class)
internal sealed interface UpdateSubscriptionError {
  @Serializable
  @JsonClassDiscriminator("type")
  /** 현재 SDK 버전에서 처리 가능한 응답을 나타냅니다. */
  public sealed interface Recognized : UpdateSubscriptionError {
    public val message: String?
  }
  /** 현재 SDK 버전에서 알 수 없는 응답을 나타냅니다. */
  @Serializable
  public data object Unrecognized : UpdateSubscriptionError
}


internal object UpdateSubscriptionErrorSerializer : JsonContentPolymorphicSerializer<UpdateSubscriptionError>(UpdateSubscriptionError::class) {
  override fun selectDeserializer(element: JsonElement): KSerializer<out UpdateSubscriptionError> =
    when (element.jsonObject["type"]?.jsonPrimitive?.contentOrNull) {
      "FORBIDDEN" -> ForbiddenError.serializer()
      "INVALID_REQUEST" -> InvalidRequestError.serializer()
      "SUBSCRIPTION_CURRENCY_MISMATCH" -> SubscriptionCurrencyMismatchError.serializer()
      "SUBSCRIPTION_CUSTOMER_EMAIL_REQUIRED" -> SubscriptionCustomerEmailRequiredError.serializer()
      "SUBSCRIPTION_INTERVAL_MISMATCH" -> SubscriptionIntervalMismatchError.serializer()
      "SUBSCRIPTION_NOT_FOUND" -> SubscriptionNotFoundError.serializer()
      "SUBSCRIPTION_ONE_TIME_PRODUCT_NOT_ADDABLE" -> SubscriptionOneTimeProductNotAddableError.serializer()
      "SUBSCRIPTION_PRODUCT_ARCHIVED" -> SubscriptionProductArchivedError.serializer()
      "SUBSCRIPTION_PRODUCT_BILLING_PAUSED" -> SubscriptionProductBillingPausedError.serializer()
      "SUBSCRIPTION_PRODUCT_NOT_FOUND" -> SubscriptionProductNotFoundError.serializer()
      "SUBSCRIPTION_STATUS_NOT_ALLOWED" -> SubscriptionStatusNotAllowedError.serializer()
      "UNAUTHORIZED" -> UnauthorizedError.serializer()
      else -> UpdateSubscriptionError.Unrecognized.serializer()
    }
}
