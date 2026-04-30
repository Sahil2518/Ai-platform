from typing import List, Tuple
from core.schemas import AppConfig

def validate_app_config(config: AppConfig) -> List[str]:
    """
    Stage 4: Refinement Layer.
    Performs cross-layer semantic validation on the generated AppConfig.
    Returns a list of error messages. Empty list means valid.
    """
    errors = []
    
    # 1. DB Schema Validation
    db_table_names = {table.name for table in config.database}
    
    for table in config.database:
        for relation in table.relations:
            if relation.target_table not in db_table_names:
                errors.append(f"DB Error in table '{table.name}': Relation targets unknown table '{relation.target_table}'")

    # 2. Auth Schema Validation
    auth_roles = {role.name for role in config.auth.roles}
    
    if config.auth.default_role not in auth_roles:
        errors.append(f"Auth Error: Default role '{config.auth.default_role}' is not defined in roles list.")

    # 3. API Schema Validation
    api_paths = {endpoint.path for endpoint in config.api}
    
    for endpoint in config.api:
        # Check table references
        for table in endpoint.interacts_with_tables:
            if table not in db_table_names:
                errors.append(f"API Error in endpoint '{endpoint.path}': Interacts with unknown table '{table}'")
        
        # Check role references
        for role in endpoint.allowed_roles:
            if role not in auth_roles:
                errors.append(f"API Error in endpoint '{endpoint.path}': Allowed role '{role}' is not defined in Auth schema.")

    # 4. UI Schema Validation
    # Helper to recursively check UI components
    def check_ui_component(component, page_path):
        if component.data_source_api and component.data_source_api not in api_paths:
            errors.append(f"UI Error on page '{page_path}': Component '{component.id}' references unknown API '{component.data_source_api}'")
        for child in component.children:
            check_ui_component(child, page_path)

    for page in config.ui:
        for role in page.accessible_by_roles:
            if role not in auth_roles:
                errors.append(f"UI Error on page '{page.path}': Accessible by unknown role '{role}'")
        
        for layout_comp in page.layout:
            check_ui_component(layout_comp, page.path)

    return errors
