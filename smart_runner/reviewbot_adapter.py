
class ReviewBot:
    def get_risk_score(self, changed_files):
        high_keywords=["payment","auth","security"]
        for f in changed_files:
            if any(k in f.lower() for k in high_keywords):
                return "HIGH"
        return "LOW"
