from flask import Flask, render_template, request, jsonify
from modules.query_parser import QueryParser
from modules.data_fetcher import DataFetcher
from modules.response_generator import ResponseGenerator
import json

app = Flask(__name__)

# Initialize components
query_parser = QueryParser()
data_fetcher = DataFetcher(use_sample_data=True)  # Start with sample data
response_generator = ResponseGenerator()

@app.route('/')
def home():
    """Render the main interface"""
    return render_template('index.html')

@app.route('/ask', methods=['POST'])
def ask_question():
    """API endpoint to process questions"""
    try:
        # Get question from request
        data = request.get_json()
        question = data.get('question', '').strip()
        
        if not question:
            return jsonify({
                "error": "No question provided",
                "answer": "Please enter a question about agricultural or climate data."
            })
        
        # Reset data sources for new query
        data_fetcher.reset_sources()
        
        # Step 1: Parse the question
        parsed_query = query_parser.parse_question(question)
        print(f"Parsed query: {json.dumps(parsed_query, indent=2)}")
        
        # Step 2: Fetch relevant data based on parsed query
        data_results = {}
        
        if parsed_query["intent"] == "compare_rainfall_crops":
            states = parsed_query["entities"]["states"]
            years = parsed_query["entities"]["years"]
            top_n = parsed_query["entities"]["top_n"]
            
            if states:
                # Fetch rainfall data
                data_results["rainfall"] = data_fetcher.fetch_rainfall_data(states, years)
                # Fetch crop data
                data_results["crops"] = data_fetcher.fetch_crop_data(states, top_n)
        
        # Step 3: Generate response
        sources = data_fetcher.get_data_sources()
        response = response_generator.generate_response(parsed_query, data_results, sources)
        
        return jsonify(response)
        
    except Exception as e:
        print(f"Error processing question: {str(e)}")
        return jsonify({
            "error": "Internal server error",
            "answer": "I encountered an error while processing your question. Please try again."
        })

@app.route('/api/sample_questions', methods=['GET'])
def get_sample_questions():
    """Return sample questions for the UI"""
    sample_questions = [
        "Compare the average annual rainfall in Kerala and Tamil Nadu for the last 3 years. In parallel, list the top 2 most produced crops in each of those states during the same period.",
        "What is the rainfall difference between Karnataka and Maharashtra over the last 4 years?",
        "Show me the top 3 crops in Kerala and Tamil Nadu with their production volumes."
    ]
    return jsonify({"sample_questions": sample_questions})

if __name__ == '__main__':
    print("Starting Project Samarth Prototype...")
    print("Access the application at: http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)