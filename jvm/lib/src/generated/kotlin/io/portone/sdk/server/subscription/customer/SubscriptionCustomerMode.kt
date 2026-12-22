package io.portone.sdk.server.subscription.customer

import kotlinx.serialization.KSerializer
import kotlinx.serialization.Serializable
import kotlinx.serialization.SerializationException
import kotlinx.serialization.descriptors.PrimitiveKind
import kotlinx.serialization.descriptors.PrimitiveSerialDescriptor
import kotlinx.serialization.descriptors.SerialDescriptor
import kotlinx.serialization.encoding.Decoder
import kotlinx.serialization.encoding.Encoder

/** 구독 고객 모드 */
@Serializable(SubscriptionCustomerModeSerializer::class)
public sealed interface SubscriptionCustomerMode {
  public val value: String
  /** 실 채널 */
  @Serializable(LiveSerializer::class)
  public data object Live : SubscriptionCustomerMode {
    override val value: String = "LIVE"
  }
  public object LiveSerializer : KSerializer<Live> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(Live::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): Live = decoder.decodeString().let {
      if (it != "LIVE") {
        throw SerializationException("Expected LIVE")
      } else {
        return Live
      }
    }
    override fun serialize(encoder: Encoder, value: Live): Unit = encoder.encodeString(value.value)
  }
  /** 테스트 채널 */
  @Serializable(TestSerializer::class)
  public data object Test : SubscriptionCustomerMode {
    override val value: String = "TEST"
  }
  public object TestSerializer : KSerializer<Test> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(Test::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): Test = decoder.decodeString().let {
      if (it != "TEST") {
        throw SerializationException("Expected TEST")
      } else {
        return Test
      }
    }
    override fun serialize(encoder: Encoder, value: Test): Unit = encoder.encodeString(value.value)
  }
  /** 현재 SDK 버전에서 알 수 없는 응답을 나타냅니다. */
  @ConsistentCopyVisibility
  public data class Unrecognized internal constructor(override val value: String) : SubscriptionCustomerMode
}


public object SubscriptionCustomerModeSerializer : KSerializer<SubscriptionCustomerMode> {
  override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(SubscriptionCustomerMode::class.java.name, PrimitiveKind.STRING)
  override fun deserialize(decoder: Decoder): SubscriptionCustomerMode {
    val value = decoder.decodeString()
    return when (value) {
      "LIVE" -> SubscriptionCustomerMode.Live
      "TEST" -> SubscriptionCustomerMode.Test
      else -> SubscriptionCustomerMode.Unrecognized(value)
    }
  }
  override fun serialize(encoder: Encoder, value: SubscriptionCustomerMode): Unit = encoder.encodeString(value.value)
}
