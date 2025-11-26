from transformers import pipeline

_model = None  # cache the model


def _get_model():
    global _model
    if _model is None:
        # Free Hugging Face text2text model – no API key needed
        _model = pipeline("text2text-generation", model="google/flan-t5-base")
    return _model


def _run_llm(prompt: str,
             max_len: int = 512,
             min_len: int = 80) -> str:
    """
    Call the model with settings that encourage longer answers.
    """
    model = _get_model()
    result = model(
        prompt,
        max_length=max_len,      # allow longer text
        min_length=min_len,      # try not to stop after 1 line
        num_return_sequences=1,
        no_repeat_ngram_size=3,  # reduce repetition
        num_beams=4,             # beam search = a bit more thoughtful
        early_stopping=True,
    )
    return result[0]["generated_text"]


def explain_topic(topic: str) -> str:
    prompt = (
        f"Explain the topic '{topic}' in detail in simple English. "
        f"Write at least 8 to 10 sentences (around 150 to 200 words)."
    )
    return _run_llm(prompt, max_len=512, min_len=80)


def summarize_text(text: str) -> str:
    prompt = (
        "Summarize the following text in 4 to 6 simple sentences:\n\n"
        f"{text}"
    )
    return _run_llm(prompt, max_len=256, min_len=40)


def quiz_from_topic(topic: str) -> str:
    prompt = (
        f"Create 5 different quiz questions with one-line answers about '{topic}'. "
        "Use this format:\n"
        "1. Question?\nAnswer: ...\n"
        "2. Question?\nAnswer: ...\n"
        "3. Question?\nAnswer: ...\n"
        "4. Question?\nAnswer: ...\n"
        "5. Question?\nAnswer: ...\n"
        "Do not repeat the same question."
    )
    return _run_llm(prompt, max_len=320, min_len=80)
