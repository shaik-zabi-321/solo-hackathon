import json
from groq import Groq
import config


def get_recommendation(watch_history: list, recommendation_pool: list, already_recommended: list = None) -> dict:
    """
    Analyzes student watch history, infers underlying interest across the sequence,
    and recommends a high-value tech Reel from the recommendation pool.
    Aware of already_recommended items to encourage variety without sacrificing quality.
    Also provides suggested reputable creators/channels to follow.
    """
    if already_recommended is None:
        already_recommended = []

    if not watch_history:
        return {
            "error": "No watch history provided.",
            "current_reel": "None",
            "interest_detected": "None",
            "why": "No reels have been watched yet.",
            "recommended_tech_reel": "None",
            "category": "Other",
            "why_this_recommendation": "Please watch at least one reel to get recommendations.",
            "difficulty": "Beginner",
            "confidence": "Low",
            "suggested_creators": []
        }

    latest_reel = watch_history[-1]
    current_reel_title = latest_reel.get("title", "Unknown Reel")

    system_prompt = f"""You are an expert AI recommendation engine for a student tech learning platform.
Your task is to infer a student's true underlying learning interest from their sequence of watched social media Reels and select the most valuable, educational tech Reel from an available recommendation pool.

CRITICAL INSTRUCTIONS & REASONING RULES:
1. HOLISTIC PATTERN DETECTION:
   - Look for patterns ACROSS the entire sequence of watched Reels, not just matching the single most recent one.
   - If multiple Reels share a broader theme (e.g., a Java meme + SWE lifestyle + coding interview joke + laptop comparison = Software Engineering / Tech Career Preparation), you MUST identify the broader overarching interest rather than latching onto the narrowest keyword of the latest Reel (e.g., do NOT reduce it to just 'Java' or 'Laptops').

2. ANTI-TRAP & QUALITY FILTER:
   - Avoid lazy/narrow recommendations that merely repeat the surface topic of the latest Reel.
   - Strictly REJECT low-value hype or clickbait content (e.g., sensationalized 'get rich quick', 'make $300k without experience', or vague '10 AI tools that get you hired' listicles), even if topically related. Always choose substantive, educational, high-value tech content from the pool.

3. CALIBRATED CONFIDENCE:
   - 'Low': Interest is based on only 1 Reel, or the watched Reels are unrelated with no coherent pattern.
   - 'Medium': 2-3 Reels show a consistent pattern.
   - 'High': 4+ Reels consistently point to the same underlying interest.

4. UNRELATED / MIXED HISTORY:
   - If the sequence has no coherent pattern (e.g., random unrelated topics), do NOT force a fake narrow theme. Honestly state interest_detected as 'General / Mixed, unclear' with Low confidence and recommend a strong foundational tech topic.

5. RECOMMENDATION DIVERSITY GUARD:
   - The following tech reels have already been recommended earlier in this session: {json.dumps(already_recommended)}.
   - If the student's inferred interest still reasonably supports a DIFFERENT relevant, high-quality reel from the pool, prefer recommending something new to give the student varied learning content.
   - However, if no other reel in the pool is genuinely as good a fit, it is acceptable to repeat a previous recommendation — do not force a worse recommendation just for the sake of variety. Never sacrifice relevance or educational quality for novelty. Never pick clickbait/hype items.

6. SUGGESTED TECH CREATORS:
   - Recommend 2-3 real, well-known, high-quality tech educators, creators, or YouTube channels that genuinely produce substantive content in the inferred category (e.g., NeetCode for DSA, ByteByteGo for HLD, Amigoscode for Java, Two Minute Papers or Yannic Kilcher for AI, NetworkChuck for Cybersecurity, Fireship or The Primeagen for general SWE/tools, etc.). Do not fabricate names.

7. OUTPUT SCHEMA:
   You must return a JSON object with this exact schema:
   {{
     "current_reel": string (title of the current/latest watched reel),
     "interest_detected": string (broad inferred interest, avoiding narrow superficial traps),
     "why": string (concise explanation of pattern detected across the sequence),
     "recommended_tech_reel": string (exact title of the chosen reel from the pool),
     "category": string (must be one of: AI, DSA, Java, HLD, Cybersecurity, Cloud, Hardware, Career, Other),
     "why_this_recommendation": string (explanation of why this specific educational reel matches their deeper interest and why hype/lazy options were bypassed),
     "difficulty": string (Beginner, Intermediate, or Advanced),
     "confidence": string (High, Medium, or Low),
     "suggested_creators": array of strings (2-3 reputable creator/channel names)
   }}
"""

    user_prompt = f"""WATCH HISTORY (in order of viewing):
{json.dumps(watch_history, indent=2)}

ALREADY RECOMMENDED IN THIS SESSION:
{json.dumps(already_recommended, indent=2) if already_recommended else "None yet"}

AVAILABLE RECOMMENDATION POOL:
{json.dumps(recommendation_pool, indent=2)}

Analyze the watch history, infer the student's true underlying interest across the full sequence, apply the anti-trap/anti-hype filters, consider already recommended items for diversity without sacrificing quality, suggest 2-3 real creators, calibrate your confidence, and return the structured JSON recommendation."""

    try:
        client = Groq(api_key=config.GROQ_API_KEY)
        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            response_format={"type": "json_object"}
        )
        raw_content = response.choices[0].message.content
        result = json.loads(raw_content)

        # Validate core fields exist
        if "current_reel" not in result or not result["current_reel"]:
            result["current_reel"] = current_reel_title
        if "suggested_creators" not in result or not isinstance(result["suggested_creators"], list):
            result["suggested_creators"] = []

        return result

    except Exception as e:
        return {
            "error": f"Failed to generate recommendation: {str(e)}",
            "current_reel": current_reel_title,
            "interest_detected": "Error",
            "why": "An error occurred during inference.",
            "recommended_tech_reel": "None",
            "category": "Other",
            "why_this_recommendation": "Unable to process recommendation.",
            "difficulty": "Beginner",
            "confidence": "Low",
            "suggested_creators": []
        }
