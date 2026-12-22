package io.portone.sdk.server.common

import kotlinx.serialization.KSerializer
import kotlinx.serialization.Serializable
import kotlinx.serialization.SerializationException
import kotlinx.serialization.descriptors.PrimitiveKind
import kotlinx.serialization.descriptors.PrimitiveSerialDescriptor
import kotlinx.serialization.descriptors.SerialDescriptor
import kotlinx.serialization.encoding.Decoder
import kotlinx.serialization.encoding.Encoder

/** 구독 종료 사유 */
@Serializable(SubscriptionEndReasonSerializer::class)
public sealed interface SubscriptionEndReason {
  public val value: String
  /** 해지 */
  @Serializable(CanceledSerializer::class)
  public data object Canceled : SubscriptionEndReason {
    override val value: String = "CANCELED"
  }
  public object CanceledSerializer : KSerializer<Canceled> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(Canceled::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): Canceled = decoder.decodeString().let {
      if (it != "CANCELED") {
        throw SerializationException("Expected CANCELED")
      } else {
        return Canceled
      }
    }
    override fun serialize(encoder: Encoder, value: Canceled): Unit = encoder.encodeString(value.value)
  }
  /** 일회성 상품 소진 */
  @Serializable(OneTimeExhaustedSerializer::class)
  public data object OneTimeExhausted : SubscriptionEndReason {
    override val value: String = "ONE_TIME_EXHAUSTED"
  }
  public object OneTimeExhaustedSerializer : KSerializer<OneTimeExhausted> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(OneTimeExhausted::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): OneTimeExhausted = decoder.decodeString().let {
      if (it != "ONE_TIME_EXHAUSTED") {
        throw SerializationException("Expected ONE_TIME_EXHAUSTED")
      } else {
        return OneTimeExhausted
      }
    }
    override fun serialize(encoder: Encoder, value: OneTimeExhausted): Unit = encoder.encodeString(value.value)
  }
  /** 종료일 도달 */
  @Serializable(EndDateReachedSerializer::class)
  public data object EndDateReached : SubscriptionEndReason {
    override val value: String = "END_DATE_REACHED"
  }
  public object EndDateReachedSerializer : KSerializer<EndDateReached> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(EndDateReached::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): EndDateReached = decoder.decodeString().let {
      if (it != "END_DATE_REACHED") {
        throw SerializationException("Expected END_DATE_REACHED")
      } else {
        return EndDateReached
      }
    }
    override fun serialize(encoder: Encoder, value: EndDateReached): Unit = encoder.encodeString(value.value)
  }
  /** 현재 SDK 버전에서 알 수 없는 응답을 나타냅니다. */
  @ConsistentCopyVisibility
  public data class Unrecognized internal constructor(override val value: String) : SubscriptionEndReason
}


public object SubscriptionEndReasonSerializer : KSerializer<SubscriptionEndReason> {
  override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(SubscriptionEndReason::class.java.name, PrimitiveKind.STRING)
  override fun deserialize(decoder: Decoder): SubscriptionEndReason {
    val value = decoder.decodeString()
    return when (value) {
      "CANCELED" -> SubscriptionEndReason.Canceled
      "ONE_TIME_EXHAUSTED" -> SubscriptionEndReason.OneTimeExhausted
      "END_DATE_REACHED" -> SubscriptionEndReason.EndDateReached
      else -> SubscriptionEndReason.Unrecognized(value)
    }
  }
  override fun serialize(encoder: Encoder, value: SubscriptionEndReason): Unit = encoder.encodeString(value.value)
}
