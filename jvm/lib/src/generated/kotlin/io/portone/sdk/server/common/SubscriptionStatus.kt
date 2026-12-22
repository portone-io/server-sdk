package io.portone.sdk.server.common

import kotlinx.serialization.KSerializer
import kotlinx.serialization.Serializable
import kotlinx.serialization.SerializationException
import kotlinx.serialization.descriptors.PrimitiveKind
import kotlinx.serialization.descriptors.PrimitiveSerialDescriptor
import kotlinx.serialization.descriptors.SerialDescriptor
import kotlinx.serialization.encoding.Decoder
import kotlinx.serialization.encoding.Encoder

/** 구독 상태 */
@Serializable(SubscriptionStatusSerializer::class)
public sealed interface SubscriptionStatus {
  public val value: String
  /** 청구 중 */
  @Serializable(ActiveSerializer::class)
  public data object Active : SubscriptionStatus {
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
  /**
   * 첫 회차 미수납
   *
   * 첫 회차 대금을 아직 받지 못한 상태입니다. 첫 청구가 실패했거나, 사전 등록한 구독이 구독 등록(결제수단 등록과 첫 결제)을 기다리는 중입니다. 첫 회차 대금을 받으면 청구 중이 됩니다.
   */
  @Serializable(IncompleteSerializer::class)
  public data object Incomplete : SubscriptionStatus {
    override val value: String = "INCOMPLETE"
  }
  public object IncompleteSerializer : KSerializer<Incomplete> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(Incomplete::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): Incomplete = decoder.decodeString().let {
      if (it != "INCOMPLETE") {
        throw SerializationException("Expected INCOMPLETE")
      } else {
        return Incomplete
      }
    }
    override fun serialize(encoder: Encoder, value: Incomplete): Unit = encoder.encodeString(value.value)
  }
  /** 일시중지 */
  @Serializable(PausedSerializer::class)
  public data object Paused : SubscriptionStatus {
    override val value: String = "PAUSED"
  }
  public object PausedSerializer : KSerializer<Paused> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(Paused::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): Paused = decoder.decodeString().let {
      if (it != "PAUSED") {
        throw SerializationException("Expected PAUSED")
      } else {
        return Paused
      }
    }
    override fun serialize(encoder: Encoder, value: Paused): Unit = encoder.encodeString(value.value)
  }
  /** 종료 */
  @Serializable(EndedSerializer::class)
  public data object Ended : SubscriptionStatus {
    override val value: String = "ENDED"
  }
  public object EndedSerializer : KSerializer<Ended> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(Ended::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): Ended = decoder.decodeString().let {
      if (it != "ENDED") {
        throw SerializationException("Expected ENDED")
      } else {
        return Ended
      }
    }
    override fun serialize(encoder: Encoder, value: Ended): Unit = encoder.encodeString(value.value)
  }
  /** 현재 SDK 버전에서 알 수 없는 응답을 나타냅니다. */
  @ConsistentCopyVisibility
  public data class Unrecognized internal constructor(override val value: String) : SubscriptionStatus
}


public object SubscriptionStatusSerializer : KSerializer<SubscriptionStatus> {
  override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(SubscriptionStatus::class.java.name, PrimitiveKind.STRING)
  override fun deserialize(decoder: Decoder): SubscriptionStatus {
    val value = decoder.decodeString()
    return when (value) {
      "ACTIVE" -> SubscriptionStatus.Active
      "INCOMPLETE" -> SubscriptionStatus.Incomplete
      "PAUSED" -> SubscriptionStatus.Paused
      "ENDED" -> SubscriptionStatus.Ended
      else -> SubscriptionStatus.Unrecognized(value)
    }
  }
  override fun serialize(encoder: Encoder, value: SubscriptionStatus): Unit = encoder.encodeString(value.value)
}
