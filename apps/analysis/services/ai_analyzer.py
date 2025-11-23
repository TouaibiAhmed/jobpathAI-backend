# apps/analysis/services/ai_analyzer.py
# pseudocode / skeleton - implement with your chosen provider (OpenAI, Anthropic, etc.)
def analyze_resume_text(resume_text: str, job_description: str = None) -> dict:
    """
    Returns structure:
    {
      "ats_score": int,
      "match_percentage": int,
      "score_breakdown": {...},
      "skills_detected": [...],
      "missing_keywords": [...],
      "suggestions": [...]
    }
    """
    # 1) call LLM / custom heuristics to analyze formatting, keywords, skills
    # 2) return dictionary in the shape you want
    raise NotImplementedError
