from openai import OpenAI
from scraper import fetch_website_contents


def format_messages(
    system_prompt: str, user_prompt_prefix: str, user_prompt_suffix: str | None = None
):
    return [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt_prefix + (user_prompt_suffix or "")},
    ]


def summarize_website(
    system_prompt: str, user_prompt_prefix: str, user_prompt_suffix: str | None = None
):
    website = fetch_website_contents(user_prompt_suffix)
    response = OpenAI().chat.completions.create(
        model="gpt-6-luna",
        reasoning_effort="none",
        messages=format_messages(system_prompt, user_prompt_prefix, website),
    )

    return response.choices[0].message.content
