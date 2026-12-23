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

@Serializable(GetSubscriptionInvoicesErrorSerializer::class)
internal sealed interface GetSubscriptionInvoicesError {
  @Serializable
  @JsonClassDiscriminator("type")
  /** 현재 SDK 버전에서 처리 가능한 응답을 나타냅니다. */
  public sealed interface Recognized : GetSubscriptionInvoicesError {
    public val message: String?
  }
  /** 현재 SDK 버전에서 알 수 없는 응답을 나타냅니다. */
  @Serializable
  public data object Unrecognized : GetSubscriptionInvoicesError
}


internal object GetSubscriptionInvoicesErrorSerializer : JsonContentPolymorphicSerializer<GetSubscriptionInvoicesError>(GetSubscriptionInvoicesError::class) {
  override fun selectDeserializer(element: JsonElement): KSerializer<out GetSubscriptionInvoicesError> =
    when (element.jsonObject["type"]?.jsonPrimitive?.contentOrNull) {
      "FORBIDDEN" -> ForbiddenError.serializer()
      "INVALID_REQUEST" -> InvalidRequestError.serializer()
      "SUBSCRIPTION_NOT_FOUND" -> SubscriptionNotFoundError.serializer()
      "UNAUTHORIZED" -> UnauthorizedError.serializer()
      else -> GetSubscriptionInvoicesError.Unrecognized.serializer()
    }
}
