"""
LLM Client Wrapper
Provides a unified interface for LLM interactions.
"""

import os
import json
from typing import Optional


class LLMClient:
    """Wrapper for LLM API interactions."""
    
    def __init__(self, api_key: Optional[str] = None, model: str = "gpt-3.5-turbo"):
        """
        Initialize LLM client.
        
        Args:
            api_key: API key for LLM service (defaults to OPENAI_API_KEY env var)
            model: Model name to use
        """
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        self.model = model
        self._client = None
        self._initialize_client()
    
    def _initialize_client(self):
        """Initialize the LLM client."""
        try:
            from openai import OpenAI
            if self.api_key:
                self._client = OpenAI(api_key=self.api_key)
            else:
                print("Warning: No API key provided. Using mock responses.")
                self._client = None
        except ImportError:
            print("Warning: OpenAI library not installed. Using mock responses.")
            self._client = None
    
    def generate(self, prompt: str, max_tokens: int = 1000) -> str:
        """
        Generate a response from the LLM.
        
        Args:
            prompt: Input prompt
            max_tokens: Maximum tokens in response
            
        Returns:
            Generated text response
        """
        if self._client is None:
            return self._mock_response(prompt)
        
        try:
            response = self._client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a helpful food and recipe assistant. Always return valid JSON when requested."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=max_tokens,
                temperature=0.7
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            print(f"LLM API error: {e}")
            return self._mock_response(prompt)
    
    def _mock_response(self, prompt: str) -> str:
        """Generate a mock response when LLM is not available."""
        # Simple keyword-based mock responses
        prompt_lower = prompt.lower()
        
        if "preference" in prompt_lower or "classify" in prompt_lower:
            return json.dumps({
                "detected_preferences": ["spicy", "vegetarian"],
                "primary_taste": "spicy",
                "dietary_type": "vegetarian",
                "meal_characteristic": "light",
                "confidence": 0.8
            })
        
        elif "cuisine" in prompt_lower or "location" in prompt_lower:
            return json.dumps({
                "primary_cuisines": ["Indian", "North Indian", "South Indian"],
                "all_cuisines": ["Indian", "North Indian", "South Indian", "Punjabi"],
                "reasoning": "Based on location, Indian cuisines are most relevant"
            })
        
        elif "select" in prompt_lower and "dish" in prompt_lower:
            return json.dumps({
                "dish_name": "Vegetable Biryani",
                "cuisine": "Indian",
                "meal_type": "dinner",
                "dietary_type": "vegetarian",
                "taste_profile": "spicy and aromatic",
                "reasoning": "Matches vegetarian preference, dinner meal type, and Indian cuisine",
                "difficulty": "medium",
                "prep_time": "45"
            })
        
        elif "recipe" in prompt_lower or "generate" in prompt_lower:
            return json.dumps({
                "dish_name": "Vegetable Biryani",
                "description": "A fragrant and flavorful rice dish with mixed vegetables and aromatic spices.",
                "prep_time": "20",
                "cook_time": "45",
                "servings": "4",
                "ingredients": [
                    {"name": "Basmati rice", "quantity": "2", "unit": "cups"},
                    {"name": "Mixed vegetables", "quantity": "2", "unit": "cups"},
                    {"name": "Onions", "quantity": "2", "unit": "medium"},
                    {"name": "Ginger-garlic paste", "quantity": "1", "unit": "tbsp"},
                    {"name": "Biryani masala", "quantity": "2", "unit": "tsp"},
                    {"name": "Turmeric", "quantity": "1", "unit": "tsp"},
                    {"name": "Ghee", "quantity": "3", "unit": "tbsp"},
                    {"name": "Yogurt", "quantity": "1/2", "unit": "cup"},
                    {"name": "Mint leaves", "quantity": "1/4", "unit": "cup"},
                    {"name": "Coriander leaves", "quantity": "1/4", "unit": "cup"}
                ],
                "instructions": [
                    "Step 1: Wash and soak basmati rice for 30 minutes, then parboil with whole spices.",
                    "Step 2: Heat ghee in a pan and sauté sliced onions until golden brown.",
                    "Step 3: Add ginger-garlic paste and cook until fragrant.",
                    "Step 4: Add mixed vegetables and cook for 5 minutes.",
                    "Step 5: Add biryani masala, turmeric, and salt. Mix well.",
                    "Step 6: Add yogurt and cook for 2-3 minutes.",
                    "Step 7: Layer the parboiled rice over the vegetables.",
                    "Step 8: Add mint and coriander leaves on top.",
                    "Step 9: Cover and cook on low heat for 20-25 minutes (dum cooking).",
                    "Step 10: Let it rest for 10 minutes, then fluff and serve hot."
                ],
                "tips": [
                    "Use aged basmati rice for best results",
                    "Don't skip the dum cooking step for authentic flavor",
                    "Serve with raita and pickle"
                ],
                "nutrition_info": {
                    "calories": "~450 per serving",
                    "protein": "12g",
                    "carbs": "75g",
                    "fat": "12g"
                }
            })
        
        # Default response
        return json.dumps({"message": "Mock response", "status": "ok"})

