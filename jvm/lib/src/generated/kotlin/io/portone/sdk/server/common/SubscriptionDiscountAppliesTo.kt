package io.portone.sdk.server.common

import kotlinx.serialization.KSerializer
import kotlinx.serialization.Serializable
import kotlinx.serialization.json.JsonClassDiscriminator
import kotlinx.serialization.json.JsonContentPolymorphicSerializer
import kotlinx.serialization.json.JsonElement
import kotlinx.serialization.json.contentOrNull
import kotlinx.serialization.json.jsonObject
import kotlinx.serialization.json.jsonPrimitive

@Serializable(SubscriptionDiscountAppliesToSerializer::class)
public sealed interface SubscriptionDiscountAppliesTo {
  @Serializable
  @JsonClassDiscriminator("type")
  /** 현재 SDK 버전에서 처리 가능한 응답을 나타냅니다. */
  public sealed interface Recognized : SubscriptionDiscountAppliesTo {
  }
  /** 현재 SDK 버전에서 알 수 없는 응답을 나타냅니다. */
  @Serializable
  public data object Unrecognized : SubscriptionDiscountAppliesTo
}


public object SubscriptionDiscountAppliesToSerializer : JsonContentPolymorphicSerializer<SubscriptionDiscountAppliesTo>(SubscriptionDiscountAppliesTo::class) {
  override fun selectDeserializer(element: JsonElement): KSerializer<out SubscriptionDiscountAppliesTo> =
    when (element.jsonObject["type"]?.jsonPrimitive?.contentOrNull) {
      "PRODUCTS" -> SubscriptionDiscountAppliesToProducts.serializer()
      "SUBSCRIPTION" -> SubscriptionDiscountAppliesToSubscription.serializer()
      else -> SubscriptionDiscountAppliesTo.Unrecognized.serializer()
    }
}
