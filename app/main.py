from app.schemas.profile import ProfessionalProfile
from app.agent.profile_loader import load_professional_profile
from app.agent.agent import answer_question
from app.schemas.chat import ChatRequest


profile = load_professional_profile()
print(profile.model_dump_json(indent=4))
