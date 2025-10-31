"""
Sample data for quick prototyping - replace with real API calls later
"""

SAMPLE_RAINFALL_DATA = {
    "Kerala": {
        "2019": 2876, "2020": 2954, "2021": 3123, "2022": 2789, "2023": 3012
    },
    "Tamil Nadu": {
        "2019": 998, "2020": 1123, "2021": 1054, "2022": 987, "2023": 1109
    },
    "Karnataka": {
        "2019": 1245, "2020": 1187, "2021": 1321, "2022": 1198, "2023": 1267
    },
    "Maharashtra": {
        "2019": 1456, "2020": 1321, "2021": 1543, "2022": 1432, "2023": 1487
    }
}

SAMPLE_CROP_DATA = {
    "Kerala": {
        "Rice": 650000, "Coconut": 820000, "Rubber": 345000, 
        "Tea": 125000, "Coffee": 98000, "Cashew": 67000
    },
    "Tamil Nadu": {
        "Rice": 1250000, "Sugarcane": 945000, "Cotton": 423000,
        "Groundnut": 356000, "Maize": 287000, "Millets": 198000
    },
    "Karnataka": {
        "Rice": 980000, "Coffee": 234000, "Sugarcane": 876000,
        "Cotton": 543000, "Maize": 432000, "Ragi": 321000
    },
    "Maharashtra": {
        "Rice": 876000, "Sugarcane": 1567000, "Cotton": 765000,
        "Soybean": 543000, "Wheat": 432000, "Pulses": 398000
    }
}

DATA_SOURCES = {
    "rainfall": "Source: India Meteorological Department (IMD) via data.gov.in - Rainfall Data 2019-2023",
    "crops": "Source: Ministry of Agriculture & Farmers Welfare via data.gov.in - Crop Production Statistics 2019-2023"
}