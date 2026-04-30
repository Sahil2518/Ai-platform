from typing import List
from core.schemas import AppConfig
from core.llm import generate_structured
import json

def repair_config(draft_config: AppConfig, errors: List[str]) -> AppConfig:
    """
    Repair Engine:
    Takes a draft AppConfig and a list of validation errors.
    Prompts the LLM to fix the specific errors while keeping the rest of the config intact.
    """
    system_prompt = (
        "You are the Repair Engine of an application compiler. "
        "The previous generation step resulted in cross-layer consistency errors. "
        "Your task is to fix ONLY the errors mentioned below and output the corrected AppConfig. "
        "Do not change parts of the configuration that are already correct."
    )
    
    error_str = "\n".join([f"- {err}" for err in errors])
    
    prompt = f"""
    Fix the following errors in the AppConfig:
    
    === ERRORS ===
    {error_str}
    
    === CURRENT APP CONFIG ===
    {draft_config.model_dump_json(indent=2)}
    """
    
    repaired_config = generate_structured(
        model_class=AppConfig,
        prompt=prompt,
        system=system_prompt,
        max_tokens=4000
    )
    
    return repaired_config
