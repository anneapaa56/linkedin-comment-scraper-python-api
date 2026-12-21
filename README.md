<div align="center">

# LinkedIn Post Comments Scraper

**A Python-powered LinkedIn Post Comments Scraper that runs an Apify Actor, collects the available results, and exports the returned dataset to a JSON file.**

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python&logoColor=white)
![Apify](https://img.shields.io/badge/Powered%20by-Apify-00C4B3?logo=apify&logoColor=white)
![Output](https://img.shields.io/badge/Output-JSON-brightgreen)

</div>

## Overview

This project provides a Python interface for running the [bhansalisoft/linkedin-post-comments-scraper](https://apify.com/bhansalisoft/linkedin-post-comments-scraper) Apify Actor. Pass a LinkedIn post URL and optional comment limit/run settings. The script waits for the Actor, retrieves its dataset, and exports the returned comments to JSON.

### Features

- Run the [bhansalisoft/linkedin-post-comments-scraper](https://apify.com/bhansalisoft/linkedin-post-comments-scraper) Apify Actor.
- Pass a LinkedIn post URL.
- Set the maximum number of comments with `Limit` (the Actor describes 0 as unlimited).
- Configure `Run_Last` and `Delay`.
- Retrieve dataset records and save them to a UTF-8 JSON file.

## Requirements

- Python 3.9 or later
- An Apify account
- An Apify API token
- Access to the `bhansalisoft/linkedin-post-comments-scraper` Actor

## Installation

Clone this repository:

```bash
git clone https://github.com/YOUR_USERNAME/linkedin_post_comments_scraper.git
cd linkedin_post_comments_scraper
```

Install the dependency:

```bash
pip install -r requirements.txt
```

## Configure your Apify API token

Create an API token in your Apify account and set it as an environment variable. Do not commit your token to GitHub.

**Windows Command Prompt**

```cmd
set APIFY_API_TOKEN=YOUR_APIFY_API_TOKEN
```

**Windows PowerShell**

```powershell
$env:APIFY_API_TOKEN="YOUR_APIFY_API_TOKEN"
```

**Linux / macOS**

```bash
export APIFY_API_TOKEN="YOUR_APIFY_API_TOKEN"
```

## Usage

### Command-line usage

```bash
python linkedin_post_comments_scraper.py --url "YOUR_LINKEDIN_POST_URL"
```

Additional example:

```bash
python linkedin_post_comments_scraper.py --url "YOUR_LINKEDIN_POST_URL" --limit 500 --delay 5 --output comments.json
```

### Command-line parameters

| Parameter | Required | Default | Description |
|---|---:|---|---|
| `--url` | Yes | `—` | LinkedIn post URL passed as `Linkedin_Post_Url`. |
| `--limit` | No | ``100`` | Comment limit. Actor input documentation says 0/blank means unlimited. |
| `--run-last` | No | ``False`` | Sets `Run_Last` to true when supplied. |
| `--delay` | No | ``5`` | Delay value passed as a string. |
| `--output` | No | `Generated filename` | JSON output path. |

## Use as a Python module

You can import the scraper class into another Python application:

```python
import os
from linkedin_post_comments_scraper import LinkedInPostCommentsScraper

scraper = LinkedInPostCommentsScraper(os.environ["APIFY_API_TOKEN"])
result = scraper.scrape(
    linkedin_post_url="YOUR_LINKEDIN_POST_URL",
    limit=100,
    run_last=False,
    delay="5",
    output_file="comments.json"
)
print(result["success"])
print(result["total_records"])
print(result["output_file"])
```

## Actor input

The Python wrapper sends the following input to the Apify Actor:

```json
{
    "Linkedin_Post_Url": "https://www.linkedin.com/posts/your-post/",
    "Limit": 100,
    "Run_Last": false,
    "Delay": "5"
}
```

The values are configurable through the scraper parameters. The Actor input schema documents `Limit` as an integer with a default of 100; its description says 0 or blank means unlimited.

## JSON output

After the Actor finishes, the script downloads the dataset items and writes them to a JSON file.

Example structure (illustrative only; actual fields depend on the Actor's dataset):

```json
[
    {
        "comment": "Example comment text",
        "commenter": "Example profile"
    }
]
```

The output file preserves the records returned by the Actor. The script does not impose a fixed output schema or rename the Actor's fields.

## Return value

When called as a Python function, `scrape()` returns a dictionary with this structure:

```json
{
    "success": true,
    "run_id": "APIFY_RUN_ID",
    "run_status": "SUCCEEDED",
    "dataset_id": "APIFY_DATASET_ID",
    "dataset_url": "https://console.apify.com/storage/datasets/APIFY_DATASET_ID",
    "total_records": 1,
    "output_file": "/absolute/path/results.json",
    "data": []
}
```

- `success`: Whether the run completed successfully and the result file was written.
- `run_id`: Apify run identifier.
- `run_status`: Status returned by Apify.
- `dataset_id`: Apify default dataset identifier, if provided.
- `dataset_url`: Link to the dataset, if provided.
- `total_records`: Number of dataset records retrieved.
- `output_file`: Absolute path to the saved JSON file.
- `data`: Dataset records returned by the Actor.

## How it works

1. Read the Apify API token from the environment.
2. Build the Actor input using the supplied parameters.
3. Start the `bhansalisoft/linkedin-post-comments-scraper` Actor and wait for it to finish.
4. Get the run's default dataset ID, if available.
5. Retrieve the dataset items.
6. Save all retrieved items to the requested JSON file.

## Troubleshooting

**Missing API token**

Make sure `APIFY_API_TOKEN` is set in the terminal or environment where the script is running.

**Actor run failed**

Check the Actor run in the [Apify Console](https://console.apify.com/) for its status, logs, and input validation errors.

**No dataset ID returned**

The script writes an empty JSON array if the run has no default dataset. Check the Actor run status and logs in Apify Console.

**Empty JSON output**

An empty array means no dataset items were returned. Verify the input parameters and review the Actor run logs.

**Permission or Actor access error**

Confirm that your Apify account can access the Actor and that your API token is valid.


## Responsible use

Use this tool only for lawful purposes and data you are authorized to access. Review LinkedIn's terms, Apify's terms, applicable privacy and data-protection laws, and your organization's data-handling requirements. Do not use the tool to access private data or bypass access controls. Protect personal data and credentials, including cookies, and use them only for permitted purposes.

## Apify Actor

This Python project uses:

[bhansalisoft/linkedin-post-comments-scraper](https://apify.com/bhansalisoft/linkedin-post-comments-scraper)

For Actor-specific input options, output fields, and usage limits, refer to the Actor page.

## License

Add the license that applies to this repository. If you choose the MIT License, include the full MIT License text in a `LICENSE` file.
