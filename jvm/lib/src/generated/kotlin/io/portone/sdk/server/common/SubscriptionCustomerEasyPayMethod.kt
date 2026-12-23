package io.portone.sdk.server.common

import kotlinx.serialization.KSerializer
import kotlinx.serialization.Serializable
import kotlinx.serialization.json.JsonClassDiscriminator
import kotlinx.serialization.json.JsonContentPolymorphicSerializer
import kotlinx.serialization.json.JsonElement
import kotlinx.serialization.json.contentOrNull
import kotlinx.serialization.json.jsonObject
import kotlinx.serialization.json.jsonPrimitive

@Serializable(SubscriptionCustomerEasyPayMethodSerializer::class)
public sealed interface SubscriptionCustomerEasyPayMethod {
  @Serializable
  @JsonClassDiscriminator("type")
  /** 현재 SDK 버전에서 처리 가능한 응답을 나타냅니다. */
  public sealed interface Recognized : SubscriptionCustomerEasyPayMethod {
  }
  /** 현재 SDK 버전에서 알 수 없는 응답을 나타냅니다. */
  @Serializable
  public data object Unrecognized : SubscriptionCustomerEasyPayMethod
}


public object SubscriptionCustomerEasyPayMethodSerializer : JsonContentPolymorphicSerializer<SubscriptionCustomerEasyPayMethod>(SubscriptionCustomerEasyPayMethod::class) {
  override fun selectDeserializer(element: JsonElement): KSerializer<out SubscriptionCustomerEasyPayMethod> =
    when (element.jsonObject["type"]?.jsonPrimitive?.contentOrNull) {
      "CARD" -> SubscriptionCustomerEasyPayCard.serializer()
      "CHARGE" -> SubscriptionCustomerEasyPayCharge.serializer()
      "TRANSFER" -> SubscriptionCustomerEasyPayTransfer.serializer()
      else -> SubscriptionCustomerEasyPayMethod.Unrecognized.serializer()
    }
}
