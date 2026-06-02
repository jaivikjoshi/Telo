from app.services.ai_receptionist import MockAIReceptionistService


def test_escalation_detection(db_session):
    service = MockAIReceptionistService(db_session)

    intent = service.classify_intent("I am angry and need a manager for this complaint")

    assert intent == "escalation"
    assert service.should_escalate("I need a human for a refund", intent)
