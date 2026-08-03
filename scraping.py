"""
Scraping Review Shopee Indonesia dari Google Play Store

Author : Jun
Project: Analisis Sentimen Dicoding

Output:
data/shopee_raw.csv
"""

import pandas as pd
from google_play_scraper import reviews, Sort
from tqdm import tqdm
import os

# ======================================================
# KONFIGURASI
# ======================================================

APP_ID = "com.shopee.id"

TARGET_REVIEW = 10000

OUTPUT_FILE = "data/shopee_raw.csv"

LANG = "id"

COUNTRY = "id"

# ======================================================


def scrape_reviews():

    review_list = []
    continuation_token = None

    print("=" * 50)
    print("SCRAPING REVIEW SHOPEE")
    print("=" * 50)

    with tqdm(total=TARGET_REVIEW) as pbar:

        while len(review_list) < TARGET_REVIEW:

            result, continuation_token = reviews(
                APP_ID,
                lang=LANG,
                country=COUNTRY,
                sort=Sort.NEWEST,
                count=200,
                continuation_token=continuation_token,
            )

            if not result:
                print("\nReview sudah habis.")
                break

            review_list.extend(result)

            pbar.update(len(result))

            if continuation_token is None:
                break

    return review_list[:TARGET_REVIEW]


def convert_dataframe(review_list):

    data = []

    for review in review_list:

        data.append({
            "reviewId": review["reviewId"],
            "userName": review["userName"],
            "score": review["score"],
            "content": review["content"],
            "thumbsUpCount": review["thumbsUpCount"],
            "reviewCreatedVersion": review["reviewCreatedVersion"],
            "at": review["at"],
            "replyContent": review["replyContent"],
            "repliedAt": review["repliedAt"],
        })

    return pd.DataFrame(data)


def main():

    os.makedirs("data", exist_ok=True)

    review_list = scrape_reviews()

    df = convert_dataframe(review_list)

    df.drop_duplicates(subset="reviewId", inplace=True)

    df.to_csv(
        OUTPUT_FILE,
        index=False,
        encoding="utf-8-sig"
    )

    print("\n==============================")
    print("Scraping selesai")
    print("==============================")

    print(f"Total Review : {len(df)}")
    print(f"Disimpan ke  : {OUTPUT_FILE}")


if __name__ == "__main__":
    main()