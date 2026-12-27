import os
from services.config.workout_config import PROMPT

DEFAULT_GROQ_MODEL = "openai/gpt-oss-20b"
FALLBACK_GROQ_MODEL = "openai/gpt-oss-120b"


class LLMCoach:
    def __init__(self, groq_client, model=None):
        self.client = groq_client
        self.history = []
        self.system_prompt = PROMPT
        self.model = model or os.environ.get("GROQ_MODEL") or DEFAULT_GROQ_MODEL

    def _candidate_models(self):
        candidates = [self.model, FALLBACK_GROQ_MODEL]
        seen = set()
        ordered = []
        for m in candidates:
            if m and m not in seen:
                seen.add(m)
                ordered.append(m)
        return ordered

    def give_feedback(self, event, issue):
        prompt = f"Event: {event}"

        if issue:
            prompt += f" Form Issue: {issue}"

        messages = [
            {"role": "system", "content": self.system_prompt},
            *self.history[-10:],
            {"role": "user", "content": prompt},
        ]

        last_error = None
        for model_name in self._candidate_models():
            try:
                response = self.client.chat.completions.create(
                    model=model_name,
                    messages=messages,
                    temperature=0.4,
                    reasoning_effort="low",
                    max_completion_tokens=256,
                )
                content = response.choices[0].message.content
                text = (content or "").strip()
                if text:
                    self.history.append({"role": "assistant", "content": text})
                    return text
            except Exception as exc:
                last_error = exc
                continue

        if last_error:
            raise last_error
        return ""
