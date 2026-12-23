package io.portone.sdk.server.subscription.customer

import kotlinx.serialization.KSerializer
import kotlinx.serialization.Serializable
import kotlinx.serialization.SerializationException
import kotlinx.serialization.descriptors.PrimitiveKind
import kotlinx.serialization.descriptors.PrimitiveSerialDescriptor
import kotlinx.serialization.descriptors.SerialDescriptor
import kotlinx.serialization.encoding.Decoder
import kotlinx.serialization.encoding.Encoder

/** 구독 고객 삭제 사유 */
@Serializable(SubscriptionCustomerDeleteReasonSerializer::class)
public sealed interface SubscriptionCustomerDeleteReason {
  public val value: String
  /** 고객 요청 */
  @Serializable(CustomerRequestSerializer::class)
  public data object CustomerRequest : SubscriptionCustomerDeleteReason {
    override val value: String = "CUSTOMER_REQUEST"
  }
  public object CustomerRequestSerializer : KSerializer<CustomerRequest> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(CustomerRequest::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): CustomerRequest = decoder.decodeString().let {
      if (it != "CUSTOMER_REQUEST") {
        throw SerializationException("Expected CUSTOMER_REQUEST")
      } else {
        return CustomerRequest
      }
    }
    override fun serialize(encoder: Encoder, value: CustomerRequest): Unit = encoder.encodeString(value.value)
  }
  /** 장기 미이용 */
  @Serializable(LongInactiveSerializer::class)
  public data object LongInactive : SubscriptionCustomerDeleteReason {
    override val value: String = "LONG_INACTIVE"
  }
  public object LongInactiveSerializer : KSerializer<LongInactive> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(LongInactive::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): LongInactive = decoder.decodeString().let {
      if (it != "LONG_INACTIVE") {
        throw SerializationException("Expected LONG_INACTIVE")
      } else {
        return LongInactive
      }
    }
    override fun serialize(encoder: Encoder, value: LongInactive): Unit = encoder.encodeString(value.value)
  }
  /** 결제 실패 누적 */
  @Serializable(PaymentFailuresSerializer::class)
  public data object PaymentFailures : SubscriptionCustomerDeleteReason {
    override val value: String = "PAYMENT_FAILURES"
  }
  public object PaymentFailuresSerializer : KSerializer<PaymentFailures> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(PaymentFailures::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): PaymentFailures = decoder.decodeString().let {
      if (it != "PAYMENT_FAILURES") {
        throw SerializationException("Expected PAYMENT_FAILURES")
      } else {
        return PaymentFailures
      }
    }
    override fun serialize(encoder: Encoder, value: PaymentFailures): Unit = encoder.encodeString(value.value)
  }
  /** 중복 등록 */
  @Serializable(DuplicateSerializer::class)
  public data object Duplicate : SubscriptionCustomerDeleteReason {
    override val value: String = "DUPLICATE"
  }
  public object DuplicateSerializer : KSerializer<Duplicate> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(Duplicate::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): Duplicate = decoder.decodeString().let {
      if (it != "DUPLICATE") {
        throw SerializationException("Expected DUPLICATE")
      } else {
        return Duplicate
      }
    }
    override fun serialize(encoder: Encoder, value: Duplicate): Unit = encoder.encodeString(value.value)
  }
  /** 기타 */
  @Serializable(OtherSerializer::class)
  public data object Other : SubscriptionCustomerDeleteReason {
    override val value: String = "OTHER"
  }
  public object OtherSerializer : KSerializer<Other> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(Other::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): Other = decoder.decodeString().let {
      if (it != "OTHER") {
        throw SerializationException("Expected OTHER")
      } else {
        return Other
      }
    }
    override fun serialize(encoder: Encoder, value: Other): Unit = encoder.encodeString(value.value)
  }
  /** 현재 SDK 버전에서 알 수 없는 응답을 나타냅니다. */
  @ConsistentCopyVisibility
  public data class Unrecognized internal constructor(override val value: String) : SubscriptionCustomerDeleteReason
}


public object SubscriptionCustomerDeleteReasonSerializer : KSerializer<SubscriptionCustomerDeleteReason> {
  override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(SubscriptionCustomerDeleteReason::class.java.name, PrimitiveKind.STRING)
  override fun deserialize(decoder: Decoder): SubscriptionCustomerDeleteReason {
    val value = decoder.decodeString()
    return when (value) {
      "CUSTOMER_REQUEST" -> SubscriptionCustomerDeleteReason.CustomerRequest
      "LONG_INACTIVE" -> SubscriptionCustomerDeleteReason.LongInactive
      "PAYMENT_FAILURES" -> SubscriptionCustomerDeleteReason.PaymentFailures
      "DUPLICATE" -> SubscriptionCustomerDeleteReason.Duplicate
      "OTHER" -> SubscriptionCustomerDeleteReason.Other
      else -> SubscriptionCustomerDeleteReason.Unrecognized(value)
    }
  }
  override fun serialize(encoder: Encoder, value: SubscriptionCustomerDeleteReason): Unit = encoder.encodeString(value.value)
}
