import re
from typing import Dict, List

class QueryParser:
    def __init__(self):
        self.state_keywords = ["Kerala", "Tamil Nadu", "Karnataka", "Maharashtra", 
                              "Punjab", "Uttar Pradesh", "Rajasthan", "Gujarat"]
        self.crop_keywords = ["Rice", "Wheat", "Sugarcane", "Cotton", "Coconut", 
                             "Rubber", "Coffee", "Tea", "Maize", "Pulses"]
        
    def parse_question(self, question: str) -> Dict:
        """Parse natural language question into structured query"""
        question_lower = question.lower()
        
        # Extract entities
        states = self._extract_states(question)
        years = self._extract_years(question)
        crops = self._extract_crops(question)
        top_n = self._extract_top_n(question)
        
        # Determine intent
        intent = self._classify_intent(question_lower)
        
        return {
            "original_question": question,
            "intent": intent,
            "entities": {
                "states": states,
                "years": years,
                "crops": crops,
                "top_n": top_n
            },
            "timestamp": "2024"  # Default to current analysis
        }
    
    def _extract_states(self, question: str) -> List[str]:
        states = []
        for state in self.state_keywords:
            if state.lower() in question.lower():
                states.append(state)
        return states[:2]  # Return max 2 states for comparison
    
    def _extract_years(self, question: str) -> int:
        year_match = re.search(r'last\s+(\d+)\s+years', question.lower())
        return int(year_match.group(1)) if year_match else 3
    
    def _extract_crops(self, question: str) -> List[str]:
        crops = []
        for crop in self.crop_keywords:
            if crop.lower() in question.lower():
                crops.append(crop)
        return crops
    
    def _extract_top_n(self, question: str) -> int:
        top_match = re.search(r'top\s+(\d+)', question.lower())
        return int(top_match.group(1)) if top_match else 3
    
    def _classify_intent(self, question: str) -> str:
        if "compare" in question and "rainfall" in question:
            return "compare_rainfall_crops"
        elif "highest production" in question:
            return "find_max_production"
        elif "trend" in question:
            return "analyze_trend"
        elif "correlate" in question:
            return "correlate_climate"
        else:
            return "general_query"