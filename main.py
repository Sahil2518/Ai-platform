import argparse
import json
import os
from pipeline.stage1_intent import extract_intent
from pipeline.stage2_design import design_architecture
from pipeline.stage3_schema import generate_app_schema
from pipeline.stage4_refine import refine_and_validate

def compile_app(prompt: str, output_file: str):
    print(f"--- Compiling App ---")
    print(f"Prompt: {prompt}\n")
    
    print("[1/4] Extracting Intent...")
    intent = extract_intent(prompt)
    
    print("[2/4] Designing System Architecture...")
    architecture = design_architecture(intent)
    
    print("[3/4] Generating Schema (API, DB, UI, Auth)...")
    draft_config = generate_app_schema(intent, architecture)
    
    print("[4/4] Refining and Validating Cross-Layer consistency...")
    final_config = refine_and_validate(draft_config)
    
    print("\n--- Compilation Complete ---")
    
    with open(output_file, "w") as f:
        f.write(final_config.model_dump_json(indent=2))
        
    print(f"App configuration saved to {output_file}")
    
    # Inform about execution
    print("\nTo simulate execution, run the following:")
    print("1. Start simulator: uvicorn runtime.app:app --reload")
    print(f"2. Submit config: curl -X POST http://localhost:8000/simulate/start -H 'Content-Type: application/json' -d @{output_file}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="LLM Application Compiler")
    parser.add_argument("--prompt", type=str, required=True, help="Natural language description of the app")
    parser.add_argument("--output", type=str, default="app_config.json", help="Output file for the generated JSON schema")
    
    args = parser.parse_args()
    
    # Ensure ANTHROPIC_API_KEY is available or at least notify
    if not os.getenv("ANTHROPIC_API_KEY"):
        print("WARNING: ANTHROPIC_API_KEY is not set. Execution might fail if 'dummy-key-for-sim' is not supported by Instructor.")
        # For testing purposes, we can set a dummy key
    compile_app(args.prompt, args.output)
