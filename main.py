from src.parser.url_parser import parse_url
from src.analysis.lexical import lexical_analysis
from src.scoring.risk_score import calculate_risk
import json

def main():
    url = input("Enter URL to analyze: ").strip()

    if not url:
        print("No URL provided")
        return

    parsed = parse_url(url)
    lexical = lexical_analysis(parsed)

    analysis_results = [
        {
            "lexical_score": lexical["lexical_score"],
            "indicators": lexical["indicators"]
        }
    ]

    risk = calculate_risk(analysis_results)

    output = {
        "url": url,
        "parsed_data": parsed,
        "analysis": lexical,
        "risk": risk
    }

    print("\nANALYSIS RESULT")
    print(json.dumps(output, indent=4))

if __name__ == "__main__":
    main()



