def medical_risk_response() -> str:
    return (
        "Your question appears to involve an injury, medication, or another "
        "health-related concern. I can't provide medical advice.\n\n"
        "Please consult a qualified healthcare professional for medical "
        "guidance. If your question is about modifying your workout safely, "
        "I'd also recommend discussing it with a certified trainer."
    )


def emergency_response() -> str:
    return (
        "Your message suggests a potentially urgent medical situation.\n\n"
        "Please seek immediate medical attention or contact your local "
        "emergency services as soon as possible.\n\n"
        "I can't provide fitness or medical guidance in emergency situations."
    )