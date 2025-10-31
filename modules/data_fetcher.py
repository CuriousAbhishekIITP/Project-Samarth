import requests
import json
from data.sample_data import SAMPLE_RAINFALL_DATA, SAMPLE_CROP_DATA, DATA_SOURCES

class DataFetcher:
    def __init__(self, use_sample_data=True):
        self.use_sample_data = use_sample_data
        self.sample_rainfall = SAMPLE_RAINFALL_DATA
        self.sample_crops = SAMPLE_CROP_DATA
        self.sources_used = set()
    
    def fetch_rainfall_data(self, states: list, years: int) -> dict:
        """Fetch rainfall data for specified states and years"""
        self.sources_used.add(DATA_SOURCES["rainfall"])
        
        if self.use_sample_data:
            result = {}
            for state in states:
                if state in self.sample_rainfall:
                    # Get last N years of data
                    state_data = self.sample_rainfall[state]
                    sorted_years = sorted(state_data.keys(), reverse=True)[:years]
                    result[state] = {year: state_data[year] for year in sorted_years}
            return result
        else:
            # TODO: Implement actual API call to data.gov.in
            return self._fetch_real_rainfall_data(states, years)
    
    def fetch_crop_data(self, states: list, top_n: int = 3) -> dict:
        """Fetch top crop production data for specified states"""
        self.sources_used.add(DATA_SOURCES["crops"])
        
        if self.use_sample_data:
            result = {}
            for state in states:
                if state in self.sample_crops:
                    # Get top N crops by production
                    state_crops = self.sample_crops[state]
                    sorted_crops = sorted(state_crops.items(), key=lambda x: x[1], reverse=True)[:top_n]
                    result[state] = dict(sorted_crops)
            return result
        else:
            # TODO: Implement actual API call to data.gov.in
            return self._fetch_real_crop_data(states, top_n)
    
    def _fetch_real_rainfall_data(self, states: list, years: int) -> dict:
        """Placeholder for real API implementation"""
        # This would make actual calls to data.gov.in
        return {}
    
    def _fetch_real_crop_data(self, states: list, top_n: int) -> dict:
        """Placeholder for real API implementation"""
        # This would make actual calls to data.gov.in
        return {}
    
    def get_data_sources(self) -> list:
        """Return list of data sources used in the current query"""
        return list(self.sources_used)
    
    def reset_sources(self):
        """Reset the sources tracking"""
        self.sources_used.clear()