package io.portone.sdk.server.common

import kotlinx.serialization.KSerializer
import kotlinx.serialization.Serializable
import kotlinx.serialization.SerializationException
import kotlinx.serialization.descriptors.PrimitiveKind
import kotlinx.serialization.descriptors.PrimitiveSerialDescriptor
import kotlinx.serialization.descriptors.SerialDescriptor
import kotlinx.serialization.encoding.Decoder
import kotlinx.serialization.encoding.Encoder

/** 구독 인보이스 결제 실패 유형 */
@Serializable(SubscriptionInvoicePaymentFailureTypeSerializer::class)
public sealed interface SubscriptionInvoicePaymentFailureType {
  public val value: String
  /** 결제사 거절 */
  @Serializable(PgProviderSerializer::class)
  public data object PgProvider : SubscriptionInvoicePaymentFailureType {
    override val value: String = "PG_PROVIDER"
  }
  public object PgProviderSerializer : KSerializer<PgProvider> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(PgProvider::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): PgProvider = decoder.decodeString().let {
      if (it != "PG_PROVIDER") {
        throw SerializationException("Expected PG_PROVIDER")
      } else {
        return PgProvider
      }
    }
    override fun serialize(encoder: Encoder, value: PgProvider): Unit = encoder.encodeString(value.value)
  }
  /** 빌링키 없음 */
  @Serializable(BillingKeyNotFoundSerializer::class)
  public data object BillingKeyNotFound : SubscriptionInvoicePaymentFailureType {
    override val value: String = "BILLING_KEY_NOT_FOUND"
  }
  public object BillingKeyNotFoundSerializer : KSerializer<BillingKeyNotFound> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(BillingKeyNotFound::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): BillingKeyNotFound = decoder.decodeString().let {
      if (it != "BILLING_KEY_NOT_FOUND") {
        throw SerializationException("Expected BILLING_KEY_NOT_FOUND")
      } else {
        return BillingKeyNotFound
      }
    }
    override fun serialize(encoder: Encoder, value: BillingKeyNotFound): Unit = encoder.encodeString(value.value)
  }
  /** 삭제된 빌링키 */
  @Serializable(BillingKeyAlreadyDeletedSerializer::class)
  public data object BillingKeyAlreadyDeleted : SubscriptionInvoicePaymentFailureType {
    override val value: String = "BILLING_KEY_ALREADY_DELETED"
  }
  public object BillingKeyAlreadyDeletedSerializer : KSerializer<BillingKeyAlreadyDeleted> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(BillingKeyAlreadyDeleted::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): BillingKeyAlreadyDeleted = decoder.decodeString().let {
      if (it != "BILLING_KEY_ALREADY_DELETED") {
        throw SerializationException("Expected BILLING_KEY_ALREADY_DELETED")
      } else {
        return BillingKeyAlreadyDeleted
      }
    }
    override fun serialize(encoder: Encoder, value: BillingKeyAlreadyDeleted): Unit = encoder.encodeString(value.value)
  }
  /** 채널 없음 */
  @Serializable(ChannelNotFoundSerializer::class)
  public data object ChannelNotFound : SubscriptionInvoicePaymentFailureType {
    override val value: String = "CHANNEL_NOT_FOUND"
  }
  public object ChannelNotFoundSerializer : KSerializer<ChannelNotFound> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(ChannelNotFound::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): ChannelNotFound = decoder.decodeString().let {
      if (it != "CHANNEL_NOT_FOUND") {
        throw SerializationException("Expected CHANNEL_NOT_FOUND")
      } else {
        return ChannelNotFound
      }
    }
    override fun serialize(encoder: Encoder, value: ChannelNotFound): Unit = encoder.encodeString(value.value)
  }
  /** 결제 시도 횟수 초과 */
  @Serializable(MaxTransactionCountReachedSerializer::class)
  public data object MaxTransactionCountReached : SubscriptionInvoicePaymentFailureType {
    override val value: String = "MAX_TRANSACTION_COUNT_REACHED"
  }
  public object MaxTransactionCountReachedSerializer : KSerializer<MaxTransactionCountReached> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(MaxTransactionCountReached::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): MaxTransactionCountReached = decoder.decodeString().let {
      if (it != "MAX_TRANSACTION_COUNT_REACHED") {
        throw SerializationException("Expected MAX_TRANSACTION_COUNT_REACHED")
      } else {
        return MaxTransactionCountReached
      }
    }
    override fun serialize(encoder: Encoder, value: MaxTransactionCountReached): Unit = encoder.encodeString(value.value)
  }
  /** 잘못된 결제 요청 */
  @Serializable(InvalidRequestSerializer::class)
  public data object InvalidRequest : SubscriptionInvoicePaymentFailureType {
    override val value: String = "INVALID_REQUEST"
  }
  public object InvalidRequestSerializer : KSerializer<InvalidRequest> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(InvalidRequest::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): InvalidRequest = decoder.decodeString().let {
      if (it != "INVALID_REQUEST") {
        throw SerializationException("Expected INVALID_REQUEST")
      } else {
        return InvalidRequest
      }
    }
    override fun serialize(encoder: Encoder, value: InvalidRequest): Unit = encoder.encodeString(value.value)
  }
  /** 포트원 내부 오류 */
  @Serializable(PortoneErrorSerializer::class)
  public data object PortoneError : SubscriptionInvoicePaymentFailureType {
    override val value: String = "PORTONE_ERROR"
  }
  public object PortoneErrorSerializer : KSerializer<PortoneError> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(PortoneError::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): PortoneError = decoder.decodeString().let {
      if (it != "PORTONE_ERROR") {
        throw SerializationException("Expected PORTONE_ERROR")
      } else {
        return PortoneError
      }
    }
    override fun serialize(encoder: Encoder, value: PortoneError): Unit = encoder.encodeString(value.value)
  }
  /** 현재 SDK 버전에서 알 수 없는 응답을 나타냅니다. */
  @ConsistentCopyVisibility
  public data class Unrecognized internal constructor(override val value: String) : SubscriptionInvoicePaymentFailureType
}


public object SubscriptionInvoicePaymentFailureTypeSerializer : KSerializer<SubscriptionInvoicePaymentFailureType> {
  override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(SubscriptionInvoicePaymentFailureType::class.java.name, PrimitiveKind.STRING)
  override fun deserialize(decoder: Decoder): SubscriptionInvoicePaymentFailureType {
    val value = decoder.decodeString()
    return when (value) {
      "PG_PROVIDER" -> SubscriptionInvoicePaymentFailureType.PgProvider
      "BILLING_KEY_NOT_FOUND" -> SubscriptionInvoicePaymentFailureType.BillingKeyNotFound
      "BILLING_KEY_ALREADY_DELETED" -> SubscriptionInvoicePaymentFailureType.BillingKeyAlreadyDeleted
      "CHANNEL_NOT_FOUND" -> SubscriptionInvoicePaymentFailureType.ChannelNotFound
      "MAX_TRANSACTION_COUNT_REACHED" -> SubscriptionInvoicePaymentFailureType.MaxTransactionCountReached
      "INVALID_REQUEST" -> SubscriptionInvoicePaymentFailureType.InvalidRequest
      "PORTONE_ERROR" -> SubscriptionInvoicePaymentFailureType.PortoneError
      else -> SubscriptionInvoicePaymentFailureType.Unrecognized(value)
    }
  }
  override fun serialize(encoder: Encoder, value: SubscriptionInvoicePaymentFailureType): Unit = encoder.encodeString(value.value)
}
