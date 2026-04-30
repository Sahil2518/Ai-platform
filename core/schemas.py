from pydantic import BaseModel, Field
from typing import List, Dict, Optional, Literal, Any

# =====================================================================
# STAGE 1: INTENT EXTRACTION
# =====================================================================

class Entity(BaseModel):
    name: str = Field(description="Name of the entity (e.g., User, Product)")
    description: str = Field(description="What this entity represents")
    attributes: List[str] = Field(description="Key attributes or properties mentioned")

class Role(BaseModel):
    name: str = Field(description="Name of the role (e.g., admin, customer)")
    capabilities: List[str] = Field(description="What this role is allowed to do")

class Feature(BaseModel):
    name: str = Field(description="Name of the feature")
    description: str = Field(description="Detailed description of the feature functionality")

class ExtractedIntent(BaseModel):
    app_name: str
    app_description: str
    entities: List[Entity]
    roles: List[Role]
    features: List[Feature]
    constraints: List[str] = Field(description="Technical or business constraints mentioned")
    assumptions_made: List[str] = Field(description="Any assumptions made to fill in missing details")


# =====================================================================
# STAGE 2: SYSTEM DESIGN
# =====================================================================

class ArchitectureModule(BaseModel):
    name: str = Field(description="Module name (e.g., Authentication, Catalog)")
    responsibilities: List[str]
    interacts_with: List[str] = Field(description="Names of other modules this interacts with")

class SystemArchitecture(BaseModel):
    modules: List[ArchitectureModule]
    data_flow_description: str = Field(description="High level explanation of how data flows between modules")


# =====================================================================
# STAGE 3/4: FINAL APP SCHEMA (DB, API, UI, Auth)
# =====================================================================

# --- DB SCHEMA ---
class ColumnDef(BaseModel):
    name: str
    type: Literal["string", "integer", "float", "boolean", "datetime", "uuid", "json"]
    is_primary_key: bool = False
    is_nullable: bool = False
    is_unique: bool = False

class RelationDef(BaseModel):
    type: Literal["one_to_one", "one_to_many", "many_to_many"]
    target_table: str
    foreign_key_column: str

class DBTable(BaseModel):
    name: str
    columns: List[ColumnDef]
    relations: List[RelationDef] = []


# --- API SCHEMA ---
class APIEndpoint(BaseModel):
    path: str = Field(description="Endpoint path, e.g., /api/users")
    method: Literal["GET", "POST", "PUT", "DELETE", "PATCH"]
    summary: str
    requires_auth: bool
    allowed_roles: List[str] = Field(default_factory=list, description="Roles allowed to access. Must match Auth roles.")
    request_schema: Optional[Dict[str, Any]] = Field(default=None, description="JSON schema for the request body")
    response_schema: Dict[str, Any] = Field(description="JSON schema for the response body")
    interacts_with_tables: List[str] = Field(default_factory=list, description="DB tables this endpoint reads/writes to")


# --- UI SCHEMA ---
class UIComponent(BaseModel):
    id: str
    type: Literal["table", "form", "card", "button", "input", "text", "container", "chart"]
    props: Dict[str, Any] = Field(default_factory=dict)
    data_source_api: Optional[str] = Field(default=None, description="Path of the API endpoint this component fetches data from")
    children: List["UIComponent"] = []

class UIPage(BaseModel):
    path: str = Field(description="Route for this page (e.g., /dashboard)")
    title: str
    accessible_by_roles: List[str] = Field(default_factory=list)
    layout: List[UIComponent]


# --- AUTH SCHEMA ---
class AuthRole(BaseModel):
    name: str
    inherits_from: Optional[str] = None
    permissions: List[str]

class AuthConfig(BaseModel):
    roles: List[AuthRole]
    default_role: str


# --- ROOT APP CONFIG ---
class AppConfig(BaseModel):
    app_name: str
    database: List[DBTable]
    api: List[APIEndpoint]
    ui: List[UIPage]
    auth: AuthConfig

# Resolve forward references for recursive models
UIComponent.model_rebuild()
