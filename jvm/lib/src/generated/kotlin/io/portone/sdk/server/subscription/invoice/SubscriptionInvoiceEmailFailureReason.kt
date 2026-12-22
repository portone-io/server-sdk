package io.portone.sdk.server.subscription.invoice

import kotlinx.serialization.KSerializer
import kotlinx.serialization.Serializable
import kotlinx.serialization.SerializationException
import kotlinx.serialization.descriptors.PrimitiveKind
import kotlinx.serialization.descriptors.PrimitiveSerialDescriptor
import kotlinx.serialization.descriptors.SerialDescriptor
import kotlinx.serialization.encoding.Decoder
import kotlinx.serialization.encoding.Encoder

/** 인보이스 메일 발송 실패 사유 */
@Serializable(SubscriptionInvoiceEmailFailureReasonSerializer::class)
public sealed interface SubscriptionInvoiceEmailFailureReason {
  public val value: String
  /**
   * 발신 도메인 인증 실패
   *
   * 고객사가 인증한 발신 도메인 주소를 메일 발송 서버가 거절했습니다. 도메인의 DNS 설정을 확인해 주세요.
   */
  @Serializable(SenderDomainNotVerifiedSerializer::class)
  public data object SenderDomainNotVerified : SubscriptionInvoiceEmailFailureReason {
    override val value: String = "SENDER_DOMAIN_NOT_VERIFIED"
  }
  public object SenderDomainNotVerifiedSerializer : KSerializer<SenderDomainNotVerified> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(SenderDomainNotVerified::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): SenderDomainNotVerified = decoder.decodeString().let {
      if (it != "SENDER_DOMAIN_NOT_VERIFIED") {
        throw SerializationException("Expected SENDER_DOMAIN_NOT_VERIFIED")
      } else {
        return SenderDomainNotVerified
      }
    }
    override fun serialize(encoder: Encoder, value: SenderDomainNotVerified): Unit = encoder.encodeString(value.value)
  }
  /**
   * 발송 실패
   *
   * 메일 발송 서버 오류로 보내지 못했습니다.
   */
  @Serializable(SendFailedSerializer::class)
  public data object SendFailed : SubscriptionInvoiceEmailFailureReason {
    override val value: String = "SEND_FAILED"
  }
  public object SendFailedSerializer : KSerializer<SendFailed> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(SendFailed::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): SendFailed = decoder.decodeString().let {
      if (it != "SEND_FAILED") {
        throw SerializationException("Expected SEND_FAILED")
      } else {
        return SendFailed
      }
    }
    override fun serialize(encoder: Encoder, value: SendFailed): Unit = encoder.encodeString(value.value)
  }
  /**
   * 내부 오류
   *
   * 메일을 만드는 중 포트원 내부 오류로 보내지 못했습니다.
   */
  @Serializable(InternalErrorSerializer::class)
  public data object InternalError : SubscriptionInvoiceEmailFailureReason {
    override val value: String = "INTERNAL_ERROR"
  }
  public object InternalErrorSerializer : KSerializer<InternalError> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(InternalError::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): InternalError = decoder.decodeString().let {
      if (it != "INTERNAL_ERROR") {
        throw SerializationException("Expected INTERNAL_ERROR")
      } else {
        return InternalError
      }
    }
    override fun serialize(encoder: Encoder, value: InternalError): Unit = encoder.encodeString(value.value)
  }
  /** 현재 SDK 버전에서 알 수 없는 응답을 나타냅니다. */
  @ConsistentCopyVisibility
  public data class Unrecognized internal constructor(override val value: String) : SubscriptionInvoiceEmailFailureReason
}


public object SubscriptionInvoiceEmailFailureReasonSerializer : KSerializer<SubscriptionInvoiceEmailFailureReason> {
  override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(SubscriptionInvoiceEmailFailureReason::class.java.name, PrimitiveKind.STRING)
  override fun deserialize(decoder: Decoder): SubscriptionInvoiceEmailFailureReason {
    val value = decoder.decodeString()
    return when (value) {
      "SENDER_DOMAIN_NOT_VERIFIED" -> SubscriptionInvoiceEmailFailureReason.SenderDomainNotVerified
      "SEND_FAILED" -> SubscriptionInvoiceEmailFailureReason.SendFailed
      "INTERNAL_ERROR" -> SubscriptionInvoiceEmailFailureReason.InternalError
      else -> SubscriptionInvoiceEmailFailureReason.Unrecognized(value)
    }
  }
  override fun serialize(encoder: Encoder, value: SubscriptionInvoiceEmailFailureReason): Unit = encoder.encodeString(value.value)
}
