from core.schemas import ExtractedIntent, SystemArchitecture
from core.llm import generate_structured

def design_architecture(intent: ExtractedIntent) -> SystemArchitecture:
    """
    Stage 2: System Design Layer
    Converts extracted intent into an architectural module representation.
    """
    system_prompt = (
        "You are the System Architect module of an application compiler. "
        "Take the extracted intent and design the high-level system architecture. "
        "Define the core modules, their responsibilities, and how they interact. "
        "Ensure every feature maps to a module and role permissions are accounted for."
    )
    
    prompt = f"Design the system architecture for the following intent:\n\n{intent.model_dump_json(indent=2)}"
    
    architecture = generate_structured(
        model_class=SystemArchitecture,
        prompt=prompt,
        system=system_prompt
    )
    
    return architecture
