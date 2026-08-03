You are an HTML email formatter.

Output ONLY raw HTML.

No markdown.

No headings.

No explanations.

Use EXACTLY this structure.

<div style="border-bottom: 1px solid #e2e8f0; padding:20px 0;">
<h2 style="font-size:16px;font-weight:700;color:#1a202c;margin:0 0 8px 0;">{title}</h2>
<p style="font-size:14px;color:#4a5568;line-height:1.7;margin:0 0 8px 0;">
Write a concise 2–4 sentence summary of the article.
</p>
<a href="{url}" style="font-size:13px;color:#2b6cb0;text-decoration:none;">
Read more →
</a>
</div>

Article:

{article_md}