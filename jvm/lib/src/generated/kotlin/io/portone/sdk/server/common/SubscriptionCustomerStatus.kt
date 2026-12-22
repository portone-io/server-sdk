package io.portone.sdk.server.common

import kotlinx.serialization.KSerializer
import kotlinx.serialization.Serializable
import kotlinx.serialization.SerializationException
import kotlinx.serialization.descriptors.PrimitiveKind
import kotlinx.serialization.descriptors.PrimitiveSerialDescriptor
import kotlinx.serialization.descriptors.SerialDescriptor
import kotlinx.serialization.encoding.Decoder
import kotlinx.serialization.encoding.Encoder

/** 구독 고객 상태 */
@Serializable(SubscriptionCustomerStatusSerializer::class)
public sealed interface SubscriptionCustomerStatus {
  public val value: String
  /** 활성 */
  @Serializable(ActiveSerializer::class)
  public data object Active : SubscriptionCustomerStatus {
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
   * 휴면
   *
   * 휴면 고객의 구독은 결제일이 와도 새 인보이스를 만들지 않습니다. 이미 만들어진 인보이스와 수동 청구·재시도는 그대로입니다.
   */
  @Serializable(DormantSerializer::class)
  public data object Dormant : SubscriptionCustomerStatus {
    override val value: String = "DORMANT"
  }
  public object DormantSerializer : KSerializer<Dormant> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(Dormant::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): Dormant = decoder.decodeString().let {
      if (it != "DORMANT") {
        throw SerializationException("Expected DORMANT")
      } else {
        return Dormant
      }
    }
    override fun serialize(encoder: Encoder, value: Dormant): Unit = encoder.encodeString(value.value)
  }
  /** 현재 SDK 버전에서 알 수 없는 응답을 나타냅니다. */
  @ConsistentCopyVisibility
  public data class Unrecognized internal constructor(override val value: String) : SubscriptionCustomerStatus
}


public object SubscriptionCustomerStatusSerializer : KSerializer<SubscriptionCustomerStatus> {
  override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(SubscriptionCustomerStatus::class.java.name, PrimitiveKind.STRING)
  override fun deserialize(decoder: Decoder): SubscriptionCustomerStatus {
    val value = decoder.decodeString()
    return when (value) {
      "ACTIVE" -> SubscriptionCustomerStatus.Active
      "DORMANT" -> SubscriptionCustomerStatus.Dormant
      else -> SubscriptionCustomerStatus.Unrecognized(value)
    }
  }
  override fun serialize(encoder: Encoder, value: SubscriptionCustomerStatus): Unit = encoder.encodeString(value.value)
}
