"""Corporate mail processing package."""

from .classifier import RuleBasedClassifier
from .processor import MailProcessor
from .reader import MailReader

__all__ = ["MailProcessor", "MailReader", "RuleBasedClassifier"]
