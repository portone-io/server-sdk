package io.portone.sdk.server.common

import kotlinx.serialization.KSerializer
import kotlinx.serialization.Serializable
import kotlinx.serialization.SerializationException
import kotlinx.serialization.descriptors.PrimitiveKind
import kotlinx.serialization.descriptors.PrimitiveSerialDescriptor
import kotlinx.serialization.descriptors.SerialDescriptor
import kotlinx.serialization.encoding.Decoder
import kotlinx.serialization.encoding.Encoder

/** 구독 할인 사용 상태 */
@Serializable(SubscriptionDiscountUsageStatusSerializer::class)
public sealed interface SubscriptionDiscountUsageStatus {
  public val value: String
  /** 적용 중 */
  @Serializable(ActiveSerializer::class)
  public data object Active : SubscriptionDiscountUsageStatus {
    override val value: String = "ACTIVE"
  }
  public object ActiveSerializer : KSerializer<Active> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(Active::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): Active = decoder.decodeString().let {
      if (it != "ACTIVE") {
        throw SerializationException("Expected ACTIVE")
      } else {
        return Active
      }
    }
    override fun serialize(encoder: Encoder, value: Active): Unit = encoder.encodeString(value.value)
  }
  /** 회차 소진 */
  @Serializable(ExhaustedSerializer::class)
  public data object Exhausted : SubscriptionDiscountUsageStatus {
    override val value: String = "EXHAUSTED"
  }
  public object ExhaustedSerializer : KSerializer<Exhausted> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(Exhausted::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): Exhausted = decoder.decodeString().let {
      if (it != "EXHAUSTED") {
        throw SerializationException("Expected EXHAUSTED")
      } else {
        return Exhausted
      }
    }
    override fun serialize(encoder: Encoder, value: Exhausted): Unit = encoder.encodeString(value.value)
  }
  /** 제거됨 */
  @Serializable(RemovedSerializer::class)
  public data object Removed : SubscriptionDiscountUsageStatus {
    override val value: String = "REMOVED"
  }
  public object RemovedSerializer : KSerializer<Removed> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(Removed::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): Removed = decoder.decodeString().let {
      if (it != "REMOVED") {
        throw SerializationException("Expected REMOVED")
      } else {
        return Removed
      }
    }
    override fun serialize(encoder: Encoder, value: Removed): Unit = encoder.encodeString(value.value)
  }
  /** 현재 SDK 버전에서 알 수 없는 응답을 나타냅니다. */
  @ConsistentCopyVisibility
  public data class Unrecognized internal constructor(override val value: String) : SubscriptionDiscountUsageStatus
}


public object SubscriptionDiscountUsageStatusSerializer : KSerializer<SubscriptionDiscountUsageStatus> {
  override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(SubscriptionDiscountUsageStatus::class.java.name, PrimitiveKind.STRING)
  override fun deserialize(decoder: Decoder): SubscriptionDiscountUsageStatus {
    val value = decoder.decodeString()
    return when (value) {
      "ACTIVE" -> SubscriptionDiscountUsageStatus.Active
      "EXHAUSTED" -> SubscriptionDiscountUsageStatus.Exhausted
      "REMOVED" -> SubscriptionDiscountUsageStatus.Removed
      else -> SubscriptionDiscountUsageStatus.Unrecognized(value)
    }
  }
  override fun serialize(encoder: Encoder, value: SubscriptionDiscountUsageStatus): Unit = encoder.encodeString(value.value)
}
