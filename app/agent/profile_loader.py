from pathlib import Path
from app.schemas.profile import ProfessionalProfile
def load_professional_profile()-> ProfessionalProfile:
    """Locate, Read and validate the professional profile JSON File."""
    project_dir=Path(__file__).resolve().parents[2]
    profile_path=project_dir/"data"/"professional_profile.json"
   
    json_data=profile_path.read_text(encoding="Utf-8")
    return ProfessionalProfile.model_validate_json(json_data)
