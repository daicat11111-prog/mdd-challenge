"""Evaluation metrics: F1, DER, and PER."""


def calculate_f1(references, predictions):
    """Calculate F1."""
    raise NotImplementedError


def calculate_der(references, predictions):
    """Calculate diarization error rate."""
    raise NotImplementedError


def calculate_per(references, predictions):
    """Calculate phone error rate."""
    raise NotImplementedError
