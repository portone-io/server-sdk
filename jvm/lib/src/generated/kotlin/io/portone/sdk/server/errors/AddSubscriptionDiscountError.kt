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

@Serializable(AddSubscriptionDiscountErrorSerializer::class)
internal sealed interface AddSubscriptionDiscountError {
  @Serializable
  @JsonClassDiscriminator("type")
  /** 현재 SDK 버전에서 처리 가능한 응답을 나타냅니다. */
  public sealed interface Recognized : AddSubscriptionDiscountError {
    public val message: String?
  }
  /** 현재 SDK 버전에서 알 수 없는 응답을 나타냅니다. */
  @Serializable
  public data object Unrecognized : AddSubscriptionDiscountError
}


internal object AddSubscriptionDiscountErrorSerializer : JsonContentPolymorphicSerializer<AddSubscriptionDiscountError>(AddSubscriptionDiscountError::class) {
  override fun selectDeserializer(element: JsonElement): KSerializer<out AddSubscriptionDiscountError> =
    when (element.jsonObject["type"]?.jsonPrimitive?.contentOrNull) {
      "FORBIDDEN" -> ForbiddenError.serializer()
      "INVALID_REQUEST" -> InvalidRequestError.serializer()
      "SUBSCRIPTION_DISCOUNT_ALREADY_APPLIED" -> SubscriptionDiscountAlreadyAppliedError.serializer()
      "SUBSCRIPTION_DISCOUNT_ARCHIVED" -> SubscriptionDiscountArchivedError.serializer()
      "SUBSCRIPTION_DISCOUNT_CURRENCY_MISMATCH" -> SubscriptionDiscountCurrencyMismatchError.serializer()
      "SUBSCRIPTION_DISCOUNT_NOT_FOUND" -> SubscriptionDiscountNotFoundError.serializer()
      "SUBSCRIPTION_DISCOUNT_PRODUCTS_NOT_IN_SUBSCRIPTION" -> SubscriptionDiscountProductsNotInSubscriptionError.serializer()
      "SUBSCRIPTION_DISCOUNT_REDEEM_BY_PASSED" -> SubscriptionDiscountRedeemByPassedError.serializer()
      "SUBSCRIPTION_NOT_FOUND" -> SubscriptionNotFoundError.serializer()
      "SUBSCRIPTION_STATUS_NOT_ALLOWED" -> SubscriptionStatusNotAllowedError.serializer()
      "UNAUTHORIZED" -> UnauthorizedError.serializer()
      else -> AddSubscriptionDiscountError.Unrecognized.serializer()
    }
}
