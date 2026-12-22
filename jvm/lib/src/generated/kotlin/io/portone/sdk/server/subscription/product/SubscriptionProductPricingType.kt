package io.portone.sdk.server.subscription.product

import kotlinx.serialization.KSerializer
import kotlinx.serialization.Serializable
import kotlinx.serialization.SerializationException
import kotlinx.serialization.descriptors.PrimitiveKind
import kotlinx.serialization.descriptors.PrimitiveSerialDescriptor
import kotlinx.serialization.descriptors.SerialDescriptor
import kotlinx.serialization.encoding.Decoder
import kotlinx.serialization.encoding.Encoder

/** 구독 상품 과금 유형 */
@Serializable(SubscriptionProductPricingTypeSerializer::class)
public sealed interface SubscriptionProductPricingType {
  public val value: String
  /** 정기 과금 */
  @Serializable(RecurringSerializer::class)
  public data object Recurring : SubscriptionProductPricingType {
    override val value: String = "RECURRING"
  }
  public object RecurringSerializer : KSerializer<Recurring> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(Recurring::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): Recurring = decoder.decodeString().let {
      if (it != "RECURRING") {
        throw SerializationException("Expected RECURRING")
      } else {
        return Recurring
      }
    }
    override fun serialize(encoder: Encoder, value: Recurring): Unit = encoder.encodeString(value.value)
  }
  /** 일회성 과금 */
  @Serializable(OneTimeSerializer::class)
  public data object OneTime : SubscriptionProductPricingType {
    override val value: String = "ONE_TIME"
  }
  public object OneTimeSerializer : KSerializer<OneTime> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(OneTime::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): OneTime = decoder.decodeString().let {
      if (it != "ONE_TIME") {
        throw SerializationException("Expected ONE_TIME")
      } else {
        return OneTime
      }
    }
    override fun serialize(encoder: Encoder, value: OneTime): Unit = encoder.encodeString(value.value)
  }
  /** 현재 SDK 버전에서 알 수 없는 응답을 나타냅니다. */
  @ConsistentCopyVisibility
  public data class Unrecognized internal constructor(override val value: String) : SubscriptionProductPricingType
}


public object SubscriptionProductPricingTypeSerializer : KSerializer<SubscriptionProductPricingType> {
  override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(SubscriptionProductPricingType::class.java.name, PrimitiveKind.STRING)
  override fun deserialize(decoder: Decoder): SubscriptionProductPricingType {
    val value = decoder.decodeString()
    return when (value) {
      "RECURRING" -> SubscriptionProductPricingType.Recurring
      "ONE_TIME" -> SubscriptionProductPricingType.OneTime
      else -> SubscriptionProductPricingType.Unrecognized(value)
    }
  }
  override fun serialize(encoder: Encoder, value: SubscriptionProductPricingType): Unit = encoder.encodeString(value.value)
}
