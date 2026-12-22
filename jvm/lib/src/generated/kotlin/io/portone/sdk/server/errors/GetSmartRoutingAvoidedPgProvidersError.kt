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

@Serializable(GetSmartRoutingAvoidedPgProvidersErrorSerializer::class)
internal sealed interface GetSmartRoutingAvoidedPgProvidersError {
  @Serializable
  @JsonClassDiscriminator("type")
  /** 현재 SDK 버전에서 처리 가능한 응답을 나타냅니다. */
  public sealed interface Recognized : GetSmartRoutingAvoidedPgProvidersError {
    public val message: String?
  }
  /** 현재 SDK 버전에서 알 수 없는 응답을 나타냅니다. */
  @Serializable
  public data object Unrecognized : GetSmartRoutingAvoidedPgProvidersError
}


internal object GetSmartRoutingAvoidedPgProvidersErrorSerializer : JsonContentPolymorphicSerializer<GetSmartRoutingAvoidedPgProvidersError>(GetSmartRoutingAvoidedPgProvidersError::class) {
  override fun selectDeserializer(element: JsonElement): KSerializer<out GetSmartRoutingAvoidedPgProvidersError> =
    when (element.jsonObject["type"]?.jsonPrimitive?.contentOrNull) {
      "FORBIDDEN" -> ForbiddenError.serializer()
      "INVALID_REQUEST" -> InvalidRequestError.serializer()
      "UNAUTHORIZED" -> UnauthorizedError.serializer()
      else -> GetSmartRoutingAvoidedPgProvidersError.Unrecognized.serializer()
    }
}
