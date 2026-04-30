import time
import json
from eval.dataset import DATASET
from pipeline.stage1_intent import extract_intent
from pipeline.stage2_design import design_architecture
from pipeline.stage3_schema import generate_app_schema
from pipeline.stage4_refine import refine_and_validate
from core.validator import validate_app_config
from core.llm import COST_METRICS
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def evaluate_compiler():
    """
    Runs the LLM compiler against the dataset and tracks metrics.
    """
    metrics = {
        "total_runs": len(DATASET),
        "success_count": 0,
        "failure_count": 0,
        "total_latency_seconds": 0,
        "average_latency_seconds": 0,
        "failures_by_type": {}
    }
    
    results = []

    for item in DATASET:
        logger.info(f"--- Evaluating ID {item.id} ({item.type}) ---")
        start_time = time.time()
        
        try:
            # 1. Intent
            intent = extract_intent(item.prompt)
            # 2. Architecture
            architecture = design_architecture(intent)
            # 3. Draft Schema
            draft_config = generate_app_schema(intent, architecture)
            # 4. Refinement & Repair
            final_config = refine_and_validate(draft_config, max_retries=3)
            
            # Final Validation check
            errors = validate_app_config(final_config)
            
            latency = time.time() - start_time
            metrics["total_latency_seconds"] += latency
            
            if not errors:
                metrics["success_count"] += 1
                result_status = "SUCCESS"
            else:
                metrics["failure_count"] += 1
                result_status = "FAILED_VALIDATION"
                metrics["failures_by_type"]["Validation Mismatch"] = metrics["failures_by_type"].get("Validation Mismatch", 0) + 1
                
            results.append({
                "id": item.id,
                "type": item.type,
                "status": result_status,
                "latency": latency,
                "errors": errors
            })
            
        except Exception as e:
            latency = time.time() - start_time
            metrics["total_latency_seconds"] += latency
            metrics["failure_count"] += 1
            error_type = type(e).__name__
            metrics["failures_by_type"][error_type] = metrics["failures_by_type"].get(error_type, 0) + 1
            
            results.append({
                "id": item.id,
                "type": item.type,
                "status": "FAILED_EXCEPTION",
                "latency": latency,
                "errors": [str(e)]
            })
            
    if metrics["total_runs"] > 0:
        metrics["average_latency_seconds"] = metrics["total_latency_seconds"] / metrics["total_runs"]
        
    logger.info("=== EVALUATION COMPLETE ===")
    metrics["cost_simulation"] = COST_METRICS
    logger.info(json.dumps(metrics, indent=2))
    
    # Save results to file
    with open("eval_results.json", "w") as f:
        json.dump({
            "metrics": metrics,
            "details": results
        }, f, indent=2)

if __name__ == "__main__":
    evaluate_compiler()
