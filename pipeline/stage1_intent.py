from core.schemas import ExtractedIntent
from core.llm import generate_structured

def extract_intent(raw_prompt: str) -> ExtractedIntent:
    """
    Stage 1: Intent Extraction Layer
    Converts natural language into a structured intermediate representation.
    """
    system_prompt = (
        "You are the frontend parser of an application compiler. "
        "Your job is to parse the user's natural language requirements into a strict structured representation. "
        "Identify core entities, user roles, high-level features, and technical/business constraints. "
        "If the prompt is vague, make reasonable assumptions and explicitly list them in `assumptions_made`."
    )
    
    prompt = f"Parse the following application requirements:\n\n{raw_prompt}"
    
    intent = generate_structured(
        model_class=ExtractedIntent,
        prompt=prompt,
        system=system_prompt
    )
    
    return intent
