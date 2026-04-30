from core.schemas import ExtractedIntent, SystemArchitecture, AppConfig
from core.llm import generate_structured

def generate_app_schema(intent: ExtractedIntent, architecture: SystemArchitecture) -> AppConfig:
    """
    Stage 3: Schema Generation Layer
    Converts IR into specific configurations (UI, API, DB, Auth).
    """
    system_prompt = (
        "You are the Schema Generation Engine of an application compiler. "
        "Your task is to generate the strict, complete JSON AppConfig. "
        "You must generate 4 cross-linked layers: Database Schema, API Schema, UI Schema, and Auth Schema. "
        "CRITICAL RULES:\n"
        "1. Every API endpoint must reference valid tables defined in the Database Schema.\n"
        "2. Every UI page must reference valid API endpoints.\n"
        "3. Every Auth role required by API/UI must be defined in the Auth Schema.\n"
        "4. DO NOT hallucinate fields or tables. Be exhaustive."
    )
    
    prompt = f"""
    Based on the following intent and architecture, generate the AppConfig:
    
    === INTENT ===
    {intent.model_dump_json(indent=2)}
    
    === ARCHITECTURE ===
    {architecture.model_dump_json(indent=2)}
    """
    
    config = generate_structured(
        model_class=AppConfig,
        prompt=prompt,
        system=system_prompt,
        max_tokens=4000 # App config can be large
    )
    
    return config
