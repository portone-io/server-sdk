package io.portone.sdk.server.subscription.customer

import kotlinx.serialization.KSerializer
import kotlinx.serialization.Serializable
import kotlinx.serialization.SerializationException
import kotlinx.serialization.descriptors.PrimitiveKind
import kotlinx.serialization.descriptors.PrimitiveSerialDescriptor
import kotlinx.serialization.descriptors.SerialDescriptor
import kotlinx.serialization.encoding.Decoder
import kotlinx.serialization.encoding.Encoder

/**
 * 구독 고객 결제 구분
 *
 * 처음 등록한 빌링키의 채널 유형입니다.
 */
@Serializable(SubscriptionCustomerModeFilterSerializer::class)
public sealed interface SubscriptionCustomerModeFilter {
  public val value: String
  /** 실 채널 */
  @Serializable(LiveSerializer::class)
  public data object Live : SubscriptionCustomerModeFilter {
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
  public data object Test : SubscriptionCustomerModeFilter {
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
  /**
   * 미정
   *
   * 빌링키를 등록한 적이 없어 아직 정해지지 않은 고객입니다.
   */
  @Serializable(UndecidedSerializer::class)
  public data object Undecided : SubscriptionCustomerModeFilter {
    override val value: String = "UNDECIDED"
  }
  public object UndecidedSerializer : KSerializer<Undecided> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(Undecided::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): Undecided = decoder.decodeString().let {
      if (it != "UNDECIDED") {
        throw SerializationException("Expected UNDECIDED")
      } else {
        return Undecided
      }
    }
    override fun serialize(encoder: Encoder, value: Undecided): Unit = encoder.encodeString(value.value)
  }
  /** 현재 SDK 버전에서 알 수 없는 응답을 나타냅니다. */
  @ConsistentCopyVisibility
  public data class Unrecognized internal constructor(override val value: String) : SubscriptionCustomerModeFilter
}


public object SubscriptionCustomerModeFilterSerializer : KSerializer<SubscriptionCustomerModeFilter> {
  override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(SubscriptionCustomerModeFilter::class.java.name, PrimitiveKind.STRING)
  override fun deserialize(decoder: Decoder): SubscriptionCustomerModeFilter {
    val value = decoder.decodeString()
    return when (value) {
      "LIVE" -> SubscriptionCustomerModeFilter.Live
      "TEST" -> SubscriptionCustomerModeFilter.Test
      "UNDECIDED" -> SubscriptionCustomerModeFilter.Undecided
      else -> SubscriptionCustomerModeFilter.Unrecognized(value)
    }
  }
  override fun serialize(encoder: Encoder, value: SubscriptionCustomerModeFilter): Unit = encoder.encodeString(value.value)
}
