package io.portone.sdk.server.common

import kotlinx.serialization.KSerializer
import kotlinx.serialization.Serializable
import kotlinx.serialization.json.JsonClassDiscriminator
import kotlinx.serialization.json.JsonContentPolymorphicSerializer
import kotlinx.serialization.json.JsonElement
import kotlinx.serialization.json.contentOrNull
import kotlinx.serialization.json.jsonObject
import kotlinx.serialization.json.jsonPrimitive

@Serializable(SubscriptionDiscountDurationSerializer::class)
public sealed interface SubscriptionDiscountDuration {
  @Serializable
  @JsonClassDiscriminator("type")
  /** 현재 SDK 버전에서 처리 가능한 응답을 나타냅니다. */
  public sealed interface Recognized : SubscriptionDiscountDuration {
  }
  /** 현재 SDK 버전에서 알 수 없는 응답을 나타냅니다. */
  @Serializable
  public data object Unrecognized : SubscriptionDiscountDuration
}


public object SubscriptionDiscountDurationSerializer : JsonContentPolymorphicSerializer<SubscriptionDiscountDuration>(SubscriptionDiscountDuration::class) {
  override fun selectDeserializer(element: JsonElement): KSerializer<out SubscriptionDiscountDuration> =
    when (element.jsonObject["type"]?.jsonPrimitive?.contentOrNull) {
      "CYCLES" -> SubscriptionDiscountDurationCycles.serializer()
      "FOREVER" -> SubscriptionDiscountDurationForever.serializer()
      "ONCE" -> SubscriptionDiscountDurationOnce.serializer()
      else -> SubscriptionDiscountDuration.Unrecognized.serializer()
    }
}
