package io.portone.sdk.server.subscription.invoice

import kotlinx.serialization.KSerializer
import kotlinx.serialization.Serializable
import kotlinx.serialization.SerializationException
import kotlinx.serialization.descriptors.PrimitiveKind
import kotlinx.serialization.descriptors.PrimitiveSerialDescriptor
import kotlinx.serialization.descriptors.SerialDescriptor
import kotlinx.serialization.encoding.Decoder
import kotlinx.serialization.encoding.Encoder

/** 구독 인보이스 결제 시도 계기 */
@Serializable(SubscriptionInvoicePaymentTriggerSerializer::class)
public sealed interface SubscriptionInvoicePaymentTrigger {
  public val value: String
  /** 발행 직후 자동 결제 */
  @Serializable(IssueSerializer::class)
  public data object Issue : SubscriptionInvoicePaymentTrigger {
    override val value: String = "ISSUE"
  }
  public object IssueSerializer : KSerializer<Issue> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(Issue::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): Issue = decoder.decodeString().let {
      if (it != "ISSUE") {
        throw SerializationException("Expected ISSUE")
      } else {
        return Issue
      }
    }
    override fun serialize(encoder: Encoder, value: Issue): Unit = encoder.encodeString(value.value)
  }
  /**
   * 재시도
   *
   * 고객사의 재시도와 구독 재등록 뒤 재결제입니다.
   */
  @Serializable(RetrySerializer::class)
  public data object Retry : SubscriptionInvoicePaymentTrigger {
    override val value: String = "RETRY"
  }
  public object RetrySerializer : KSerializer<Retry> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(Retry::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): Retry = decoder.decodeString().let {
      if (it != "RETRY") {
        throw SerializationException("Expected RETRY")
      } else {
        return Retry
      }
    }
    override fun serialize(encoder: Encoder, value: Retry): Unit = encoder.encodeString(value.value)
  }
  /** 구독 등록 결제창 결제 */
  @Serializable(RegistrationSerializer::class)
  public data object Registration : SubscriptionInvoicePaymentTrigger {
    override val value: String = "REGISTRATION"
  }
  public object RegistrationSerializer : KSerializer<Registration> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(Registration::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): Registration = decoder.decodeString().let {
      if (it != "REGISTRATION") {
        throw SerializationException("Expected REGISTRATION")
      } else {
        return Registration
      }
    }
    override fun serialize(encoder: Encoder, value: Registration): Unit = encoder.encodeString(value.value)
  }
  /** 현재 SDK 버전에서 알 수 없는 응답을 나타냅니다. */
  @ConsistentCopyVisibility
  public data class Unrecognized internal constructor(override val value: String) : SubscriptionInvoicePaymentTrigger
}


public object SubscriptionInvoicePaymentTriggerSerializer : KSerializer<SubscriptionInvoicePaymentTrigger> {
  override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(SubscriptionInvoicePaymentTrigger::class.java.name, PrimitiveKind.STRING)
  override fun deserialize(decoder: Decoder): SubscriptionInvoicePaymentTrigger {
    val value = decoder.decodeString()
    return when (value) {
      "ISSUE" -> SubscriptionInvoicePaymentTrigger.Issue
      "RETRY" -> SubscriptionInvoicePaymentTrigger.Retry
      "REGISTRATION" -> SubscriptionInvoicePaymentTrigger.Registration
      else -> SubscriptionInvoicePaymentTrigger.Unrecognized(value)
    }
  }
  override fun serialize(encoder: Encoder, value: SubscriptionInvoicePaymentTrigger): Unit = encoder.encodeString(value.value)
}
