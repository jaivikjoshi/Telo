from app.services.ai_receptionist import AIReceptionistService


class SummarizerService:
    def __init__(self, ai: AIReceptionistService):
        self.ai = ai

    def summarize(self, transcript: str) -> tuple[str, str, str]:
        intent = self.ai.classify_intent(transcript)
        return self.ai.create_summary(transcript), intent, self.ai.decide_next_action(transcript, intent)
