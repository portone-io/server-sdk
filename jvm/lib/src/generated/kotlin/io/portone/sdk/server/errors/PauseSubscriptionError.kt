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

@Serializable(PauseSubscriptionErrorSerializer::class)
internal sealed interface PauseSubscriptionError {
  @Serializable
  @JsonClassDiscriminator("type")
  /** 현재 SDK 버전에서 처리 가능한 응답을 나타냅니다. */
  public sealed interface Recognized : PauseSubscriptionError {
    public val message: String?
  }
  /** 현재 SDK 버전에서 알 수 없는 응답을 나타냅니다. */
  @Serializable
  public data object Unrecognized : PauseSubscriptionError
}


internal object PauseSubscriptionErrorSerializer : JsonContentPolymorphicSerializer<PauseSubscriptionError>(PauseSubscriptionError::class) {
  override fun selectDeserializer(element: JsonElement): KSerializer<out PauseSubscriptionError> =
    when (element.jsonObject["type"]?.jsonPrimitive?.contentOrNull) {
      "FORBIDDEN" -> ForbiddenError.serializer()
      "INVALID_REQUEST" -> InvalidRequestError.serializer()
      "SUBSCRIPTION_NOT_FOUND" -> SubscriptionNotFoundError.serializer()
      "SUBSCRIPTION_STATUS_NOT_ALLOWED" -> SubscriptionStatusNotAllowedError.serializer()
      "UNAUTHORIZED" -> UnauthorizedError.serializer()
      else -> PauseSubscriptionError.Unrecognized.serializer()
    }
}
