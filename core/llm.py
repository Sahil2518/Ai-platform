import os
import json
from pydantic import BaseModel
from typing import TypeVar, Type
from core.schemas import ExtractedIntent, Entity, Role, Feature, SystemArchitecture, ArchitectureModule, AppConfig, DBTable, ColumnDef, RelationDef, APIEndpoint, UIPage, UIComponent, AuthConfig, AuthRole

T = TypeVar('T', bound=BaseModel)

def generate_structured(model_class: Type[T], prompt: str, system: str = "You are a software architect.", max_tokens: int = 4000) -> T:
    """Mock LLM that returns a realistic, fully-fleshed out CRM for testing the FastAPI Simulator."""

    if model_class == ExtractedIntent:
        return ExtractedIntent(
            app_name="Cloud CRM",
            app_description="A CRM for managing contacts and premium subscriptions.",
            entities=[Entity(name="Contact", description="A customer contact", attributes=["name", "email", "phone"])],
            roles=[Role(name="admin", capabilities=["view_analytics"]), Role(name="sales", capabilities=["manage_contacts"])],
            features=[Feature(name="Contact Management", description="Add and view contacts")],
            constraints=["Must be secure"],
            assumptions_made=[]
        )
    elif model_class == SystemArchitecture:
        return SystemArchitecture(
            modules=[ArchitectureModule(name="CRM Core", responsibilities=["Manage Contacts"], interacts_with=[])],
            data_flow_description="Users interact with contacts via the API."
        )
    elif model_class == AppConfig:
        return AppConfig(
            app_name="Cloud CRM",
            database=[
                DBTable(
                    name="contacts",
                    columns=[
                        ColumnDef(name="id", type="uuid", is_primary_key=True),
                        ColumnDef(name="name", type="string"),
                        ColumnDef(name="email", type="string")
                    ],
                    relations=[]
                )
            ],
            api=[
                APIEndpoint(
                    path="/api/contacts",
                    method="GET",
                    summary="List all contacts",
                    requires_auth=True,
                    allowed_roles=["admin", "sales"],
                    response_schema={"type": "array", "items": {"type": "object"}},
                    interacts_with_tables=["contacts"]
                ),
                APIEndpoint(
                    path="/api/contacts",
                    method="POST",
                    summary="Create a new contact",
                    requires_auth=True,
                    allowed_roles=["admin", "sales"],
                    request_schema={"type": "object", "properties": {"name": {"type": "string"}, "email": {"type": "string"}}},
                    response_schema={"type": "object"},
                    interacts_with_tables=["contacts"]
                )
            ],
            ui=[
                UIPage(
                    path="/dashboard",
                    title="CRM Dashboard",
                    accessible_by_roles=["admin", "sales"],
                    layout=[
                        UIComponent(
                            id="contact_table",
                            type="table",
                            data_source_api="/api/contacts",
                            props={"columns": ["name", "email"]}
                        )
                    ]
                )
            ],
            auth=AuthConfig(
                roles=[
                    AuthRole(name="admin", permissions=["read_contacts", "write_contacts", "view_analytics"]),
                    AuthRole(name="sales", permissions=["read_contacts", "write_contacts"])
                ],
                default_role="sales"
            )
        )
    
    raise ValueError("Unknown model class")
