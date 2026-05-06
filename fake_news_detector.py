import os
import json
from typing import Dict, Any
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()


class FakeNewsDetector:
    def __init__(self):
        """Initialize the fake news detector with Gemini and Tavily Search."""
        self.api_key = os.getenv("GEMINI_API_KEY")
        self.tavily_api_key = os.getenv("TAVILY_API_KEY")
        
        if not self.api_key or not self.tavily_api_key:
            raise ValueError(
                "GEMINI_API_KEY and TAVILY_API_KEY must be set in .env file"
            )
        
        # Initialize Gemini 2.5 Flash
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash",
            api_key=self.api_key,
            temperature=0.3,
        )
        
        # Initialize Tavily Search
        self.search_tool = TavilySearchResults(
            api_key=self.tavily_api_key,
            max_results=5,
            search_depth="basic",
        )
    
    def search_evidence(self, claim: str) -> str:
        """
        Search for evidence using Tavily Search API.
        Returns formatted evidence string.
        """
        try:
            results = self.search_tool.invoke({"query": claim})
            
            if not results:
                return "No search results found."
            
            # Format search results
            evidence_text = "WEB EVIDENCE:\n\n"
            for i, result in enumerate(results, 1):
                evidence_text += f"{i}. {result.get('title', 'N/A')}\n"
                evidence_text += f"   Content: {result.get('content', 'N/A')}\n"
                evidence_text += f"   Source: {result.get('url', 'N/A')}\n\n"
            
            return evidence_text
        except Exception as e:
            return f"Error fetching evidence: {str(e)}"
    
    def analyze_claim(self, claim: str) -> Dict[str, Any]:
        """
        Analyze a claim against web evidence and return structured JSON response.
        
        Args:
            claim: The news claim to fact-check
            
        Returns:
            Dictionary with status, summary, and confidence
        """
        try:
            # Get web evidence
            evidence = self.search_evidence(claim)
            
            # Gemini system prompt for fact-checking
            system_prompt = """You are an AI fact-checking system.

Your task:
Compare the user claim against provided web evidence.

Rules:
- If strong supporting evidence exists → REAL
- If evidence contradicts the claim → FAKE
- If evidence is unclear or insufficient → NOT ENOUGH EVIDENCE
- Compare based on meaning/context
- Do NOT require exact wording matches
- Use ONLY provided evidence
- Do NOT hallucinate
- Keep summary short (max 50 words)

Return ONLY valid JSON with no additional text.

Format:
{{
  "status": "REAL or FAKE or NOT ENOUGH EVIDENCE",
  "summary": "Brief explanation of the verdict",
  "confidence": "0-100"
}}"""
            
            # Create the prompt
            prompt_template = ChatPromptTemplate.from_messages([
                ("system", system_prompt),
                ("user", "CLAIM: {claim}\n\n{evidence}")
            ])
            
            chain = prompt_template | self.llm | StrOutputParser()
            
            # Get response from Gemini
            response = chain.invoke({
                "claim": claim,
                "evidence": evidence
            })
            
            # Parse JSON response
            result = self._parse_json_response(response)
            
            return result
        
        except Exception as e:
            return {
                "status": "ERROR",
                "summary": f"Error analyzing claim: {str(e)}",
                "confidence": "0"
            }
    
    def _parse_json_response(self, response: str) -> Dict[str, Any]:
        """
        Parse JSON response from Gemini with error handling.
        
        Args:
            response: Raw string response from Gemini
            
        Returns:
            Parsed JSON dictionary
        """
        try:
            # Remove markdown code blocks if present
            response = response.strip()
            if response.startswith("```json"):
                response = response[7:]
            if response.startswith("```"):
                response = response[3:]
            if response.endswith("```"):
                response = response[:-3]
            
            response = response.strip()
            
            # Parse JSON
            result = json.loads(response)
            
            # Validate required fields
            required_fields = ["status", "summary", "confidence"]
            for field in required_fields:
                if field not in result:
                    result[field] = "N/A"
            
            # Ensure status is valid
            valid_statuses = ["REAL", "FAKE", "NOT ENOUGH EVIDENCE", "ERROR"]
            if result["status"] not in valid_statuses:
                result["status"] = "NOT ENOUGH EVIDENCE"
            
            # Extract numeric confidence value
            confidence_str = str(result["confidence"]).replace("%", "").strip()
            try:
                confidence = int(confidence_str)
                result["confidence"] = min(100, max(0, confidence))
            except ValueError:
                result["confidence"] = 50
            
            return result
        
        except json.JSONDecodeError:
            return {
                "status": "NOT ENOUGH EVIDENCE",
                "summary": "Could not parse AI response. Please try again.",
                "confidence": 0
            }
        except Exception as e:
            return {
                "status": "ERROR",
                "summary": f"Parsing error: {str(e)}",
                "confidence": 0
            }


def check_news(claim: str) -> Dict[str, Any]:
    """
    Main function to check a news claim.
    
    Args:
        claim: The news claim to fact-check
        
    Returns:
        Dictionary with fact-check results
    """
    detector = FakeNewsDetector()
    return detector.analyze_claim(claim)
