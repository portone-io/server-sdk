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

@Serializable(RegenerateSubscriptionInvoiceErrorSerializer::class)
internal sealed interface RegenerateSubscriptionInvoiceError {
  @Serializable
  @JsonClassDiscriminator("type")
  /** 현재 SDK 버전에서 처리 가능한 응답을 나타냅니다. */
  public sealed interface Recognized : RegenerateSubscriptionInvoiceError {
    public val message: String?
  }
  /** 현재 SDK 버전에서 알 수 없는 응답을 나타냅니다. */
  @Serializable
  public data object Unrecognized : RegenerateSubscriptionInvoiceError
}


internal object RegenerateSubscriptionInvoiceErrorSerializer : JsonContentPolymorphicSerializer<RegenerateSubscriptionInvoiceError>(RegenerateSubscriptionInvoiceError::class) {
  override fun selectDeserializer(element: JsonElement): KSerializer<out RegenerateSubscriptionInvoiceError> =
    when (element.jsonObject["type"]?.jsonPrimitive?.contentOrNull) {
      "FORBIDDEN" -> ForbiddenError.serializer()
      "INVALID_REQUEST" -> InvalidRequestError.serializer()
      "SUBSCRIPTION_CUSTOMER_HAS_NO_BILLING_KEY" -> SubscriptionCustomerHasNoBillingKeyError.serializer()
      "SUBSCRIPTION_INVOICE_ALREADY_REGENERATED" -> SubscriptionInvoiceAlreadyRegeneratedError.serializer()
      "SUBSCRIPTION_INVOICE_NOT_FOUND" -> SubscriptionInvoiceNotFoundError.serializer()
      "SUBSCRIPTION_INVOICE_STATUS_NOT_ALLOWED" -> SubscriptionInvoiceStatusNotAllowedError.serializer()
      "SUBSCRIPTION_STATUS_NOT_ALLOWED" -> SubscriptionStatusNotAllowedError.serializer()
      "UNAUTHORIZED" -> UnauthorizedError.serializer()
      else -> RegenerateSubscriptionInvoiceError.Unrecognized.serializer()
    }
}
