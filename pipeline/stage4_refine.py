from core.schemas import AppConfig
from core.validator import validate_app_config
from core.repair import repair_config
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def refine_and_validate(draft_config: AppConfig, max_retries: int = 3) -> AppConfig:
    """
    Stage 4: Refinement Layer
    Validates the generated AppConfig. If errors are found, runs the repair engine.
    Halts if max_retries is exceeded.
    """
    current_config = draft_config
    
    for attempt in range(max_retries):
        logger.info(f"Refinement attempt {attempt + 1}/{max_retries}...")
        
        errors = validate_app_config(current_config)
        if not errors:
            logger.info("Validation successful! No cross-layer errors found.")
            return current_config
            
        logger.warning(f"Found {len(errors)} validation errors: {errors}")
        
        if attempt < max_retries - 1:
            logger.info("Invoking Repair Engine...")
            current_config = repair_config(current_config, errors)
        else:
            logger.error("Max retries exceeded. Returning configuration with unresolved errors.")
            # Depending on strictness, we could raise an Exception here.
            # We'll return it so the caller can inspect it, but it might not be executable.
            break
            
    return current_config
