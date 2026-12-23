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

@Serializable(CreateSubscriptionInvoiceErrorSerializer::class)
internal sealed interface CreateSubscriptionInvoiceError {
  @Serializable
  @JsonClassDiscriminator("type")
  /** 현재 SDK 버전에서 처리 가능한 응답을 나타냅니다. */
  public sealed interface Recognized : CreateSubscriptionInvoiceError {
    public val message: String?
  }
  /** 현재 SDK 버전에서 알 수 없는 응답을 나타냅니다. */
  @Serializable
  public data object Unrecognized : CreateSubscriptionInvoiceError
}


internal object CreateSubscriptionInvoiceErrorSerializer : JsonContentPolymorphicSerializer<CreateSubscriptionInvoiceError>(CreateSubscriptionInvoiceError::class) {
  override fun selectDeserializer(element: JsonElement): KSerializer<out CreateSubscriptionInvoiceError> =
    when (element.jsonObject["type"]?.jsonPrimitive?.contentOrNull) {
      "FORBIDDEN" -> ForbiddenError.serializer()
      "INVALID_REQUEST" -> InvalidRequestError.serializer()
      "SUBSCRIPTION_CUSTOMER_HAS_NO_BILLING_KEY" -> SubscriptionCustomerHasNoBillingKeyError.serializer()
      "SUBSCRIPTION_NOT_FOUND" -> SubscriptionNotFoundError.serializer()
      "SUBSCRIPTION_PRODUCT_BILLING_PAUSED" -> SubscriptionProductBillingPausedError.serializer()
      "SUBSCRIPTION_PRODUCT_NOT_FOUND" -> SubscriptionProductNotFoundError.serializer()
      "SUBSCRIPTION_STATUS_NOT_ALLOWED" -> SubscriptionStatusNotAllowedError.serializer()
      "UNAUTHORIZED" -> UnauthorizedError.serializer()
      else -> CreateSubscriptionInvoiceError.Unrecognized.serializer()
    }
}
