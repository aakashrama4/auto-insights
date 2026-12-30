from scraper import scrape_autocar
from ai_processor import generate_insights
from jinja2 import Environment, FileSystemLoader
import json
import os


def generate_dashboard(news, insights):

    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

    env = Environment(loader=FileSystemLoader(os.path.join(BASE_DIR, "templates")))
    template = env.get_template("dashboard.html")

    html_output = template.render(
        news=news,
        insights=insights
    )

    output_file = os.path.join(BASE_DIR, "dashboard.html")

    with open(output_file, "w") as f:
        f.write(html_output)


def main():
    print("🚀 Scraping Autocar...")
    news = scrape_autocar()

    # ✅ DEBUG CHECK
    print(f"📰 Articles scraped: {len(news)}")

    if len(news) == 0:
        print("❌ No articles scraped. Exiting pipeline.")
        return

    print("🧠 Generating Insights...")
    insights_raw = generate_insights(news[:15])  # ✅ limit input

    print("🔍 RAW LLM OUTPUT:\n", insights_raw)

    try:
        insights = json.loads(insights_raw)
    except json.JSONDecodeError:
        print("❌ JSON parsing failed. Using fallback.")

        insights = {
            "projects": [],
            "supply_chain": [],
            "launches": [],
            "strategy": [],
            "risks": [],
            "actions": []
        }

    print("📊 Building Dashboard...")
    generate_dashboard(news, insights)

    print("✅ Done! Open dashboard.html")


if __name__ == "__main__":
    main()