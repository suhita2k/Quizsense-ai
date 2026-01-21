"""
QuizSense AI - Data Models Package
"""

from app.models.user import User, UserCreate, UserLogin, UserResponse, Token, TokenData
from app.models.quiz import Quiz, QuizQuestion, QuizRequest, QuizResponse, AnswerSubmission, QuizResult, SingleAnswer, QuestionResult, Difficulty
from app.models.performance import Performance, TopicPerformance, WeeklyReport, DashboardData, DetectedPattern, TopicStatus, Trend

__all__ = [
    # User Models
    "User",
    "UserCreate",
    "UserLogin",
    "UserResponse",
    "Token",
    "TokenData",
    
    # Quiz Models
    "Quiz",
    "QuizQuestion",
    "QuizRequest",
    "QuizResponse",
    "AnswerSubmission",
    "QuizResult",
    "SingleAnswer",
    "QuestionResult",
    "Difficulty",
    
    # Performance Models
    "Performance",
    "TopicPerformance",
    "WeeklyReport",
    "DashboardData",
    "DetectedPattern",
    "TopicStatus",
    "Trend"
]