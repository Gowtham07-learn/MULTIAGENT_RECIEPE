"""
Preference Classification Agent
Classifies user food preferences from text input.
"""

from typing import Dict, List
import json


class PreferenceClassifierAgent:
    """Agent responsible for classifying user food preferences from text."""
    
    def __init__(self, llm_client):
        """
        Initialize the preference classifier agent.
        
        Args:
            llm_client: LLM client for text analysis
        """
        self.llm_client = llm_client
        self.preference_categories = [
            "spicy", "sweet", "sour", "bitter", "umami",
            "light", "heavy", "healthy", "comfort",
            "vegan", "vegetarian", "non-vegetarian",
            "gluten-free", "dairy-free", "low-carb", "high-protein"
        ]
    
    def classify_preferences(self, user_input: str) -> Dict[str, any]:
        """
        Classify food preferences from user text input.
        
        Args:
            user_input: User's text describing their food preferences
            
        Returns:
            Dictionary containing classified preferences
        """
        prompt = f"""Analyze the following user input and classify their food preferences.
        
User Input: "{user_input}"

Classify the preferences into these categories:
- Taste preferences: spicy, sweet, sour, bitter, umami
- Meal characteristics: light, heavy, healthy, comfort
- Dietary restrictions: vegan, vegetarian, non-vegetarian, gluten-free, dairy-free, low-carb, high-protein

Return a JSON object with:
1. "detected_preferences": list of detected preference keywords
2. "primary_taste": the dominant taste preference (or null)
3. "dietary_type": vegan/vegetarian/non-vegetarian (or null)
4. "meal_characteristic": light/heavy/healthy/comfort (or null)
5. "confidence": confidence score (0-1)

Example output:
{{
    "detected_preferences": ["spicy", "vegetarian", "light"],
    "primary_taste": "spicy",
    "dietary_type": "vegetarian",
    "meal_characteristic": "light",
    "confidence": 0.9
}}

Return only valid JSON, no additional text."""

        try:
            response = self.llm_client.generate(prompt)
            # Parse JSON response
            result = json.loads(response.strip())
            return result
        except Exception as e:
            # Fallback classification
            return self._fallback_classification(user_input)
    
    def _fallback_classification(self, user_input: str) -> Dict[str, any]:
        """Fallback classification using keyword matching."""
        user_lower = user_input.lower()
        detected = []
        
        # Taste preferences
        if any(word in user_lower for word in ["spicy", "hot", "chili", "pepper"]):
            detected.append("spicy")
        if any(word in user_lower for word in ["sweet", "dessert", "sugar"]):
            detected.append("sweet")
        if any(word in user_lower for word in ["sour", "tangy", "citrus"]):
            detected.append("sour")
        
        # Dietary types
        if "vegan" in user_lower:
            detected.append("vegan")
        elif "vegetarian" in user_lower or "veg" in user_lower:
            detected.append("vegetarian")
        elif any(word in user_lower for word in ["meat", "chicken", "beef", "fish", "non-veg"]):
            detected.append("non-vegetarian")
        
        # Meal characteristics
        if any(word in user_lower for word in ["light", "simple", "easy"]):
            detected.append("light")
        if any(word in user_lower for word in ["healthy", "nutritious"]):
            detected.append("healthy")
        
        return {
            "detected_preferences": detected,
            "primary_taste": detected[0] if detected else None,
            "dietary_type": next((p for p in detected if p in ["vegan", "vegetarian", "non-vegetarian"]), None),
            "meal_characteristic": next((p for p in detected if p in ["light", "heavy", "healthy", "comfort"]), None),
            "confidence": 0.7 if detected else 0.3
        }

