import time

from news.hackernews import (
    fetch_hn_articles,
    filter_articles,
)

from news.scraper import (
    fetch_article_markdown,
)

from services.gemini_service import (
    generate_fb_content,
    generate_email_html,
)

from services.pollinations_service import (
    generate_background_image,
)

from services.cloudinary_service import (
    upload_to_cloudinary,
    build_overlay_url,
)

from services.facebook_service import (
    post_to_facebook,
)

from services.email_service import (
    send_email_digest,
)

from config import (
    MAX_ARTICLES,
    MIN_SCORE,
)


def main():
    

    print("Fetching Hacker News...")

    all_articles = fetch_hn_articles()

    candidates = filter_articles(all_articles)

    

    print(
        f"Found {len(candidates)} articles above {MIN_SCORE} points."
    )

    email_blocks = []

    processed = 0

    for article in candidates:

        if processed >= MAX_ARTICLES:
            break

        print(f"\nProcessing: {article['title']}")

        try:

            # Fetch article

            article_md = fetch_article_markdown(
                article["url"]
            )

            # Generate Facebook content

            fb_content = generate_fb_content(
                article["title"],
                article_md,
            )

            print(f"Hook: {fb_content['hook']}")

            # Generate AI Image

            image_bytes = generate_background_image(
                fb_content["imagePrompt"]
            )

            # Upload to Cloudinary

            cloud_result = upload_to_cloudinary(
                image_bytes
            )

            # Build Overlay Image

            overlay_url = build_overlay_url(
                cloud_result["public_id"],
                fb_content["hook"],
            )

            # Post to Facebook

            fb_result = post_to_facebook(
                overlay_url,
                fb_content["caption"],
                article["url"],
            )

            if fb_result:

                print(
                    f"✅ Facebook Post Created: "
                    f"{fb_result.get('post_id') or fb_result.get('id')}"
                )

            # Generate Email HTML

            email_html = generate_email_html(
                article["title"],
                article["url"],
                article_md,
            )

            email_blocks.append(email_html)

            processed += 1

            time.sleep(2)

        except Exception as e:

            print(
                f"❌ Failed to process: {article['title']}"
            )

            print(e)

            continue

    # Send Email Digest

    if email_blocks:

        try:

            send_email_digest(email_blocks)

            print("✅ Email digest sent.")

        except Exception as e:

            print("❌ Email sending failed.")

            print(e)

    else:

        print("No email content generated.")

    summary = {
    "status": "success",
    "processed_articles": processed,
    "facebook_posts": processed,
    "email_sent": len(email_blocks) > 0,
    "candidate_articles": len(candidates),
}
    # print("\n✅ Workflow finished.")
    # return summary

 
    return {
    "status": "success",
    "processed_articles": processed,
    "facebook_posts": processed,
    "email_sent": len(email_blocks) > 0,
    "candidate_articles": len(candidates),
}
    
    

if __name__ == "__main__":
    main()



    