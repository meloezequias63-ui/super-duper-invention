from .models import MotionTemplate, TemplateDict


def default_templates() -> TemplateDict:
    templates = [
        MotionTemplate('握拳模式', 35, 50, 0.6, 24),
        MotionTemplate('捏取模式', 25, 30, 0.4, 12),
        MotionTemplate('三指抓取', 20, 35, 0.5, 15),
        MotionTemplate('包覆抓取', 30, 45, 0.45, 20),
        MotionTemplate('环抱抓取', 28, 48, 0.35, 18),
        MotionTemplate('张开模式', 5, 5, 0.7, 0),
    ]
    return {t.name: t for t in templates}
