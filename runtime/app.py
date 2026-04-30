from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from typing import Dict, Any
import uvicorn
from core.schemas import AppConfig

# Import compiler pipeline
from pipeline.stage1_intent import extract_intent
from pipeline.stage2_design import design_architecture
from pipeline.stage3_schema import generate_app_schema
from pipeline.stage4_refine import refine_and_validate

app = FastAPI(title="LLM Application Compiler")

# In-memory mock database
db_mock = {}

class SimulationRequest(BaseModel):
    config: AppConfig

class CompileRequest(BaseModel):
    prompt: str

# ==========================================
# WEB INTERFACE (HTML UI)
# ==========================================
@app.get("/", response_class=HTMLResponse)
def serve_ui():
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>LLM App Compiler</title>
        <script src="https://cdn.tailwindcss.com"></script>
        <style>
            body { background-color: #0f172a; color: #f8fafc; }
            .glass {
                background: rgba(30, 41, 59, 0.7);
                backdrop-filter: blur(10px);
                border: 1px solid rgba(255, 255, 255, 0.1);
            }
            pre { white-space: pre-wrap; word-wrap: break-word; }
        </style>
    </head>
    <body class="min-h-screen flex flex-col items-center py-10 px-4">
        
        <div class="max-w-5xl w-full">
            <h1 class="text-4xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-blue-400 to-emerald-400 mb-2">
                Compiler for Software Generation
            </h1>
            <p class="text-slate-400 mb-8">Natural Language → Structured JSON Config</p>
            
            <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
                <!-- Input Section -->
                <div class="glass p-6 rounded-xl flex flex-col">
                    <label class="text-sm font-semibold text-slate-300 mb-2">Instructions / Prompt</label>
                    <textarea id="promptInput" rows="6" 
                        class="w-full bg-slate-800 border border-slate-600 rounded-lg p-4 text-slate-200 focus:outline-none focus:border-blue-500 transition-colors resize-none"
                        placeholder="e.g., Build a CRM with login, contacts, dashboard, role-based access, and premium plan..."></textarea>
                    
                    <button id="compileBtn" onclick="compileApp()" 
                        class="mt-4 bg-gradient-to-r from-blue-600 to-indigo-600 hover:from-blue-500 hover:to-indigo-500 text-white font-bold py-3 px-6 rounded-lg transition-all shadow-lg shadow-blue-500/30 flex justify-center items-center">
                        <span id="btnText">Compile to Application</span>
                        <svg id="spinner" class="animate-spin ml-2 h-5 w-5 text-white hidden" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
                            <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
                            <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
                        </svg>
                    </button>
                    
                    <div id="status" class="mt-4 text-sm text-emerald-400 hidden">Pipeline executing...</div>
                </div>

                <!-- Output Section -->
                <div class="glass p-6 rounded-xl flex flex-col h-[600px]">
                    <div class="flex justify-between items-center mb-2">
                        <label class="text-sm font-semibold text-slate-300">Generated Configuration (JSON AST)</label>
                        <span id="badge" class="bg-emerald-500/20 text-emerald-400 text-xs px-2 py-1 rounded hidden">Strict Schema Validated</span>
                    </div>
                    <div class="bg-slate-900 border border-slate-700 rounded-lg p-4 flex-grow overflow-auto">
                        <pre id="jsonOutput" class="text-sm text-green-300 font-mono"></pre>
                    </div>
                </div>
            </div>
        </div>

        <script>
            async function compileApp() {
                const prompt = document.getElementById('promptInput').value;
                if(!prompt) return alert('Please enter a prompt');
                
                const btn = document.getElementById('compileBtn');
                const btnText = document.getElementById('btnText');
                const spinner = document.getElementById('spinner');
                const status = document.getElementById('status');
                const output = document.getElementById('jsonOutput');
                const badge = document.getElementById('badge');

                // UI Loading state
                btn.disabled = true;
                btnText.innerText = "Compiling...";
                spinner.classList.remove('hidden');
                status.classList.remove('hidden');
                badge.classList.add('hidden');
                output.innerText = "";
                
                try {
                    const response = await fetch('/api/compile', {
                        method: 'POST',
                        headers: { 'Content-Type': 'application/json' },
                        body: JSON.stringify({ prompt })
                    });
                    
                    const data = await response.json();
                    
                    if(response.ok) {
                        output.innerText = JSON.stringify(data, null, 2);
                        badge.classList.remove('hidden');
                        status.innerText = "Compilation successful!";
                    } else {
                        output.innerText = "Error: " + JSON.stringify(data, null, 2);
                        status.innerText = "Compilation failed.";
                        status.className = "mt-4 text-sm text-red-400";
                    }
                } catch(e) {
                    output.innerText = "Network Error: " + e.message;
                } finally {
                    // Reset UI
                    btn.disabled = false;
                    btnText.innerText = "Compile to Application";
                    spinner.classList.add('hidden');
                }
            }
        </script>
    </body>
    </html>
    """

# ==========================================
# COMPILER ENDPOINT
# ==========================================
@app.post("/api/compile")
def compile_endpoint(request: CompileRequest):
    """
    Executes the 4-stage compilation pipeline directly from the Web UI.
    """
    try:
        # 1. Intent
        intent = extract_intent(request.prompt)
        # 2. Architecture
        architecture = design_architecture(intent)
        # 3. Draft Schema
        draft_config = generate_app_schema(intent, architecture)
        # 4. Refinement & Repair
        final_config = refine_and_validate(draft_config)
        
        return final_config.model_dump()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# ==========================================
# SIMULATOR ENDPOINT (Execution Engine)
# ==========================================
@app.post("/simulate/start")
def start_simulation(request: SimulationRequest):
    config = request.config
    
    # 1. Initialize DB tables
    for table in config.database:
        if table.name not in db_mock:
            db_mock[table.name] = []
            
    # 2. Mount API Routes dynamically
    def create_handler(endpoint):
        async def handler():
            return {
                "message": f"Successfully executed simulated endpoint: {endpoint.path}",
                "method": endpoint.method,
                "interacted_tables": endpoint.interacts_with_tables
            }
        return handler
        
    for endpoint in config.api:
        path = f"/simulate/dynamic{endpoint.path}"
        method = endpoint.method.lower()
        
        if method == "get":
            app.get(path, summary=endpoint.summary)(create_handler(endpoint))
        elif method == "post":
            app.post(path, summary=endpoint.summary)(create_handler(endpoint))
        elif method == "put":
            app.put(path, summary=endpoint.summary)(create_handler(endpoint))
        elif method == "delete":
            app.delete(path, summary=endpoint.summary)(create_handler(endpoint))
        elif method == "patch":
            app.patch(path, summary=endpoint.summary)(create_handler(endpoint))

    app.openapi_schema = None 
            
    return {
        "status": "success", 
        "message": f"Application '{config.app_name}' simulated successfully.",
        "routes_mounted": len(config.api),
        "tables_created": len(config.database)
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
