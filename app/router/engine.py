import logging
from app.config import settings

# Setup logging for the routing intelligence layer
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("NexusGate.Router")

class ComplexityRouter:
    def __init__(self):
        self.cheap_model = settings.cheap
        self.premium_model = settings.premium
        self.token_threshold = settings.complexity_threshold_tokens
        self.premium_keywords = ["optimize", "analyze", "audit", "compile", "generate"]


    def _estimate_token_count(self,text):
        """Estimates token count based on standard word-splitting heuristics."""
        # Standard rule of thumb: 1 word is roughly 1.3 tokens.
        # Splitting by spaces gives us a lightning-fast approximation.
        words = text.split()
        return int(len(words) * 1.3)

    def route_request(self,user_prompt):
        """
        Evaluates prompt metrics and returns the optimized model target string.
        """
        # 1. Calculate length/token metrics
        estimated_tokens = self._estimate_token_count(user_prompt)
        premium_tokens = any(keyword in user_prompt.lower() for keyword in self.premium_keywords)

        if estimated_tokens > self.token_threshold or premium_tokens:
            reason = "Token threshold exceeded" if estimated_tokens > self.token_threshold else "Premium keyword trigger matched"
            logger.info(
                f"🔀 Route Assigned -> PREMIUM TIER ({self.premium_model}) | Reason: {reason} ({estimated_tokens} tokens estimated).")
            return self.premium_model
        logger.info(
            f"🔀 Route Assigned -> CHEAP TIER ({self.cheap_model}) | Reason: Low complexity input ({estimated_tokens} tokens estimated).")
        return self.premium_model

# Instantiate a global routing engine for the application
router_engine = ComplexityRouter()