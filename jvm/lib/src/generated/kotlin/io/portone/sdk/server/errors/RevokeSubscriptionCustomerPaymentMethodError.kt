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

@Serializable(RevokeSubscriptionCustomerPaymentMethodErrorSerializer::class)
internal sealed interface RevokeSubscriptionCustomerPaymentMethodError {
  @Serializable
  @JsonClassDiscriminator("type")
  /** 현재 SDK 버전에서 처리 가능한 응답을 나타냅니다. */
  public sealed interface Recognized : RevokeSubscriptionCustomerPaymentMethodError {
    public val message: String?
  }
  /** 현재 SDK 버전에서 알 수 없는 응답을 나타냅니다. */
  @Serializable
  public data object Unrecognized : RevokeSubscriptionCustomerPaymentMethodError
}


internal object RevokeSubscriptionCustomerPaymentMethodErrorSerializer : JsonContentPolymorphicSerializer<RevokeSubscriptionCustomerPaymentMethodError>(RevokeSubscriptionCustomerPaymentMethodError::class) {
  override fun selectDeserializer(element: JsonElement): KSerializer<out RevokeSubscriptionCustomerPaymentMethodError> =
    when (element.jsonObject["type"]?.jsonPrimitive?.contentOrNull) {
      "FORBIDDEN" -> ForbiddenError.serializer()
      "INVALID_REQUEST" -> InvalidRequestError.serializer()
      "SUBSCRIPTION_BILLING_KEY_HAS_SCHEDULES" -> SubscriptionBillingKeyHasSchedulesError.serializer()
      "SUBSCRIPTION_BILLING_KEY_REVOKE_FAILED" -> SubscriptionBillingKeyRevokeFailedError.serializer()
      "SUBSCRIPTION_CUSTOMER_NOT_FOUND" -> SubscriptionCustomerNotFoundError.serializer()
      "UNAUTHORIZED" -> UnauthorizedError.serializer()
      else -> RevokeSubscriptionCustomerPaymentMethodError.Unrecognized.serializer()
    }
}
