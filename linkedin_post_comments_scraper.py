import argparse
import json
import os
from datetime import datetime
from pathlib import Path

from apify_client import ApifyClient


class LinkedInPostCommentsScraper:
    ACTOR_ID = "bhansalisoft/linkedin-post-comments-scraper"

    def __init__(self, api_token):
        if not api_token:
            raise ValueError("Apify API token is required.")
        self.client = ApifyClient(api_token)

    def _run_and_export(self, run_input, output_file=None):
        print("Starting Apify Actor:", self.ACTOR_ID)
        run = self.client.actor(self.ACTOR_ID).call(run_input=run_input)

        if not run:
            raise RuntimeError("Apify Actor did not return a run.")

        status = run.get("status")
        run_id = run.get("id")
        if status and status != "SUCCEEDED":
            raise RuntimeError(
                "Apify run did not succeed. Run ID: {}; status: {}. "
                "Check the run logs in Apify Console.".format(run_id, status)
            )

        dataset_id = run.get("defaultDatasetId") or run.get("default_dataset_id")
        records = []
        if dataset_id:
            records = list(self.client.dataset(dataset_id).iterate_items())

        if not output_file:
            stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output_file = "linkedin_post_comments_" + stamp + ".json"

        output_path = Path(output_file)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        with output_path.open("w", encoding="utf-8") as json_file:
            json.dump(records, json_file, ensure_ascii=False, indent=4)

        result = {
            "success": True,
            "run_id": run_id,
            "run_status": status,
            "dataset_id": dataset_id,
            "dataset_url": (
                "https://console.apify.com/storage/datasets/" + dataset_id
                if dataset_id else None
            ),
            "total_records": len(records),
            "output_file": str(output_path.resolve()),
            "data": records,
        }

        if result["dataset_url"]:
            print("Dataset:", result["dataset_url"])
        else:
            print("This Actor run did not provide a default dataset.")
        print("Total records:", len(records))
        print("JSON saved:", result["output_file"])
        return result



    def scrape(
        self, linkedin_post_url, limit=100, run_last=False,
        delay="5", output_file=None
    ):
        if not linkedin_post_url:
            raise ValueError("linkedin_post_url is required.")

        run_input = {
            "Linkedin_Post_Url": linkedin_post_url,
            "Limit": int(limit),
            "Run_Last": bool(run_last),
            "Delay": str(delay),
        }
        return self._run_and_export(run_input, output_file)



def main():
    parser = argparse.ArgumentParser(
        description="Run the LinkedIn Post Comments Scraper Actor and export its dataset to JSON."
    )

    parser.add_argument("--url", required=True, help="LinkedIn post URL.")
    parser.add_argument("--limit", type=int, default=100, help="Comment limit; 0 means unlimited according to Actor input description.")
    parser.add_argument("--run-last", action="store_true", help="Set Run_Last to true.")
    parser.add_argument("--delay", default="5", help="Extra delay value passed to the Actor.")

    parser.add_argument("--output", default=None, help="JSON output file path.")
    args = parser.parse_args()

    token = os.getenv("APIFY_API_TOKEN")
    if not token:
        parser.error("Set the APIFY_API_TOKEN environment variable first.")

    scraper = LinkedInPostCommentsScraper(token)
    result = scraper.scrape(

        linkedin_post_url=args.url,
        limit=args.limit,
        run_last=args.run_last,
        delay=args.delay,

        output_file=args.output,
    )
    summary = {
        key: result[key]
        for key in (
            "success", "run_id", "run_status", "dataset_id",
            "total_records", "output_file"
        )
    }
    print(json.dumps(summary, ensure_ascii=False, indent=4))


if __name__ == "__main__":
    main()
