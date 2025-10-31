from typing import Dict, List

class ResponseGenerator:
    def __init__(self):
        self.templates = {
            "compare_rainfall_crops": self._generate_comparison_response,
            "find_max_production": self._generate_max_production_response,
            "general_query": self._generate_general_response
        }
    
    def generate_response(self, parsed_query: Dict, data_results: Dict, sources: List[str]) -> Dict:
        """Generate natural language response based on query intent and data"""
        intent = parsed_query["intent"]
        
        if intent in self.templates:
            answer = self.templates[intent](parsed_query, data_results)
        else:
            answer = self._generate_general_response(parsed_query, data_results)
        
        return {
            "answer": answer,
            "sources": sources,
            "query_type": intent,
            "entities": parsed_query["entities"]
        }
    
    def _generate_comparison_response(self, parsed_query: Dict, data_results: Dict) -> str:
        """Generate response for rainfall and crop comparison"""
        states = parsed_query["entities"]["states"]
        years = parsed_query["entities"]["years"]
        top_n = parsed_query["entities"]["top_n"]
        
        rainfall_data = data_results.get("rainfall", {})
        crop_data = data_results.get("crops", {})
        
        response = f"## Comparison Analysis: {', '.join(states)} ({years} years)\n\n"
        
        # Rainfall comparison
        response += "### 🌧️ Rainfall Analysis:\n"
        for state in states:
            if state in rainfall_data:
                avg_rainfall = sum(rainfall_data[state].values()) / len(rainfall_data[state])
                response += f"- **{state}**: Average rainfall: {avg_rainfall:.0f} mm\n"
        
        # Crop production comparison
        response += f"\n### 🌾 Top {top_n} Crop Production:\n"
        for state in states:
            if state in crop_data:
                response += f"- **{state}**: "
                crops_list = [f"{crop} ({prod:,} tons)" for crop, prod in crop_data[state].items()]
                response += ", ".join(crops_list) + "\n"
        
        return response
    
    def _generate_max_production_response(self, parsed_query: Dict, data_results: Dict) -> str:
        """Generate response for finding maximum production"""
        # Simplified implementation
        return "Maximum production analysis would be shown here with real data integration."
    
    def _generate_general_response(self, parsed_query: Dict, data_results: Dict) -> str:
        """Generate general response for unsupported queries"""
        return f"I can help you compare agricultural and climate data between Indian states. " \
               f"Try questions like: 'Compare rainfall in Kerala and Tamil Nadu for the last 3 years " \
               f"and list top crops in each state.'"