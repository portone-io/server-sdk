package io.portone.sdk.server.common

import kotlinx.serialization.KSerializer
import kotlinx.serialization.Serializable
import kotlinx.serialization.SerializationException
import kotlinx.serialization.descriptors.PrimitiveKind
import kotlinx.serialization.descriptors.PrimitiveSerialDescriptor
import kotlinx.serialization.descriptors.SerialDescriptor
import kotlinx.serialization.encoding.Decoder
import kotlinx.serialization.encoding.Encoder

/** 구독 할인 유형 */
@Serializable(SubscriptionDiscountTypeSerializer::class)
public sealed interface SubscriptionDiscountType {
  public val value: String
  /** 정률 할인 */
  @Serializable(PercentSerializer::class)
  public data object Percent : SubscriptionDiscountType {
    override val value: String = "PERCENT"
  }
  public object PercentSerializer : KSerializer<Percent> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(Percent::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): Percent = decoder.decodeString().let {
      if (it != "PERCENT") {
        throw SerializationException("Expected PERCENT")
      } else {
        return Percent
      }
    }
    override fun serialize(encoder: Encoder, value: Percent): Unit = encoder.encodeString(value.value)
  }
  /** 정액 할인 */
  @Serializable(AmountSerializer::class)
  public data object Amount : SubscriptionDiscountType {
    override val value: String = "AMOUNT"
  }
  public object AmountSerializer : KSerializer<Amount> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(Amount::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): Amount = decoder.decodeString().let {
      if (it != "AMOUNT") {
        throw SerializationException("Expected AMOUNT")
      } else {
        return Amount
      }
    }
    override fun serialize(encoder: Encoder, value: Amount): Unit = encoder.encodeString(value.value)
  }
  /** 현재 SDK 버전에서 알 수 없는 응답을 나타냅니다. */
  @ConsistentCopyVisibility
  public data class Unrecognized internal constructor(override val value: String) : SubscriptionDiscountType
}


public object SubscriptionDiscountTypeSerializer : KSerializer<SubscriptionDiscountType> {
  override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(SubscriptionDiscountType::class.java.name, PrimitiveKind.STRING)
  override fun deserialize(decoder: Decoder): SubscriptionDiscountType {
    val value = decoder.decodeString()
    return when (value) {
      "PERCENT" -> SubscriptionDiscountType.Percent
      "AMOUNT" -> SubscriptionDiscountType.Amount
      else -> SubscriptionDiscountType.Unrecognized(value)
    }
  }
  override fun serialize(encoder: Encoder, value: SubscriptionDiscountType): Unit = encoder.encodeString(value.value)
}
