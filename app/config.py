import os
import yaml
from pydantic import BaseModel
from pydantic_settings import BaseSettings

class SecurityConfig(BaseModel):
    injection_threshold: float

class RoutingModels(BaseModel):
    cheap : str
    premium : str

class RoutingConfig(BaseModel):
    complexity_threshold_tokens : int
    models : RoutingModels

class AppConfig(BaseSettings):
    injection_threshold: float
    complexity_threshold_tokens: int
    cheap: str
    premium: str

def load_settings()->AppConfig:
    current_dir = os.path.dirname(os.path.abspath(__file__))
    root_dir = os.path.abspath(os.path.join(current_dir, ".."))
    config_path = os.path.join(root_dir, "config.yaml")

    # DEBUG: Print out everything Python sees in your root directory
    #print(f"\n📂 Python is looking in Root Directory: {root_dir}")
    #print(f"📦 Files found in Root: {os.listdir(root_dir)}")

    if not os.path.exists(config_path):
        raise FileNotFoundError(f"Could not find config.yaml at expected location: {config_path}")

    with open(config_path,'r') as f:
        raw_config = yaml.safe_load(f)
    flat_config = {
        "cheap": raw_config["routing"]["models"]["cheap"],
        "premium": raw_config["routing"]["models"]["premium"],
        "complexity_threshold_tokens": raw_config["routing"]["constraints"]["complexity_threshold_tokens"],
        "injection_threshold": raw_config["security"]["guardrails"]["injection_threshold"]
    }
    return AppConfig(**flat_config)
settings = load_settings()