from pydantic import BaseModel
from typing import List

class PromptDataset(BaseModel):
    id: int
    type: str
    prompt: str

DATASET = [
    # --- 10 REALISTIC PROMPTS ---
    PromptDataset(id=1, type="realistic", prompt="Build a CRM with login, contacts, dashboard, role-based access, and premium plan with payments. Admins can see analytics."),
    PromptDataset(id=2, type="realistic", prompt="Create an e-commerce store. Needs products, categories, shopping cart, checkout, and user accounts. Admin role to manage inventory."),
    PromptDataset(id=3, type="realistic", prompt="Design a project management tool like Trello. Boards, lists, cards, assignments, comments, and due dates. Workspaces for different teams."),
    PromptDataset(id=4, type="realistic", prompt="Build a blog platform. Authors can write posts with rich text, save drafts, publish. Readers can comment. Admins can moderate comments."),
    PromptDataset(id=5, type="realistic", prompt="Create a hospital management system. Doctors can view appointments, patients can book. Receptionists manage schedules. Secure patient records."),
    PromptDataset(id=6, type="realistic", prompt="Build a food delivery app. Restaurants manage menus. Customers browse, order, and track delivery. Delivery drivers see assigned orders. Platform admin takes a cut."),
    PromptDataset(id=7, type="realistic", prompt="Design a real estate portal. Agents can list properties with photos. Buyers can search, filter, and save favorites. Secure messaging between agent and buyer."),
    PromptDataset(id=8, type="realistic", prompt="Create a fitness tracking app. Users log workouts, track calories. Premium users get personalized AI plans. Coaches can monitor assigned users."),
    PromptDataset(id=9, type="realistic", prompt="Build an online learning platform. Instructors upload video courses. Students enroll and track progress. Quizzes with automated grading. Certificates on completion."),
    PromptDataset(id=10, type="realistic", prompt="Design a fleet management system. Track vehicles, fuel consumption, maintenance schedules. Drivers log hours. Dispatchers assign routes."),

    # --- 10 EDGE CASES ---
    # Vague
    PromptDataset(id=11, type="edge_vague", prompt="Make an app for my dog walking business."),
    PromptDataset(id=12, type="edge_vague", prompt="I need a website that makes money fast using AI."),
    PromptDataset(id=13, type="edge_vague", prompt="Build a platform for connecting people who like cars."),
    PromptDataset(id=14, type="edge_vague", prompt="An app like Uber but for doing chores."),
    
    # Conflicting
    PromptDataset(id=15, type="edge_conflicting", prompt="Build an anonymous chat app where admins know exactly who everyone is and their real names."),
    PromptDataset(id=16, type="edge_conflicting", prompt="Create a completely serverless app with no database that stores millions of user profiles securely offline forever."),
    PromptDataset(id=17, type="edge_conflicting", prompt="Design a free open source tool where users must pay a monthly subscription to even open the landing page."),
    
    # Incomplete
    PromptDataset(id=18, type="edge_incomplete", prompt="Create an inventory system. The roles are: admin and warehouse_staff. That's it."),
    PromptDataset(id=19, type="edge_incomplete", prompt="Build a social network. Give me the database tables only, but make sure the API is fast."),
    PromptDataset(id=20, type="edge_incomplete", prompt="Design an app where users can login. Stop there, no other features.")
]
