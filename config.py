import os

class Config:
    # Data.gov.in API configuration
    DATA_GOV_API_KEY = "579b464db66ec23bdd000001cdd3946e44ce4aad7209ff7b23ac11b6"  # Public key
    DATA_GOV_BASE_URL = "https://api.data.gov.in/resource"
    
    # Dataset IDs from data.gov.in
    DATASETS = {
        "rainfall": "3b01bcb8-0b14-4abf-b6f2-c1bfd384ba69",  # IMD rainfall data
        "crop_production": "9ef84268-d588-465a-a308-a864a43d0070",  # Ag production data
        "crop_statistics": "e16c75b6-7c6c-4e35-bdad-2e3e14b13f16"   # Crop statistics
    }
    
    # Application settings
    DEBUG = True
    PORT = 5000