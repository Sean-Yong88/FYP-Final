import praw
import pandas as pd
from tqdm import tqdm

# Initialize the PRAW client
reddit = praw.Reddit(
    client_id="CLIENT_ID",       # Replace with your Client ID
    client_secret="CLIENT_SECRET",  # Replace with your Client Secret
    user_agent="USER_AGENT",  # Replace with your User Agent
    username="USERNAME",         # Replace with your Reddit username
    password="PASSWORD"          # Replace with your Reddit password
)

# List of subreddits to scrape
subreddits = ["4chan", "ABoringDystopia", "askMRP", "bakchodi","benshapiro", "Boomersbeingfools", "canada", "Conservative", "ConservativesOnly", "DarkBRANDON", "daverubin", "ENLIGHTENEDCENTRISM", 
              "facepalm", "Firearms", "forwardsfromgrandma", "Fuckthealtright", "JokesOnWokes", "Jordan_Peterson_Memes", "JordanPeterson", "kotakuinaction2", "Libertarianmeme", "libsofreddit",
              "LibTears", "madliberals", "MarchAgainstNazis", "MarxistCulture", "metacanada", "NewDealAmerica", "OklahomaMAGA", "ParlerWatch", "progun", "RedPillWives",
              "Republican", "rightjerk", "samharris", "SocialDemocracy", "Socialism", "somethingiswrong2024", "stupidfuckingliberals", "TheBidenShitShow", "thedavidpakmanshow", "TheDonaldTrump2024",
              "TheMajorityReport", "themayormccheese", "TheTrumpZone", "trump", "tucker_carlson", "UnitedStatesForums", "unpopularopinion", "VoteDEM", "walkaway", "WhereAreAllTheGoodMen",
              "WhitePeopleTwitter", "WorkReform"]

# Initialize an empty list to hold all the post data
all_posts = []

# Loop through each subreddit
for subreddit_name in subreddits:
    subreddit = reddit.subreddit(subreddit_name)
    print(f"\nScraping r/{subreddit_name}...\n")

    # 1. Fetch posts using 'new' sorting (most recent posts)
    print("Fetching new posts...")
    for submission in tqdm(subreddit.new(limit=10), desc="Fetching new posts"):
        all_posts.append({
            'subreddit': subreddit_name,
            'id': submission.id,
            'title': submission.title,
            'selftext': submission.selftext,
            'created_utc': submission.created_utc,
            'score': submission.score,
            'url': submission.url,
            'thumbnail': submission.thumbnail,
            'sort_method': 'new'
        })

    # 2. Fetch posts using 'top' sorting (top posts, different time filters)
    print("\nFetching top posts for all time...")
    for submission in tqdm(subreddit.top(limit=10, time_filter="all"), desc="Fetching top posts (all time)"):
        all_posts.append({
            'subreddit': subreddit_name,
            'id': submission.id,
            'title': submission.title,
            'selftext': submission.selftext,
            'created_utc': submission.created_utc,
            'score': submission.score,
            'url': submission.url,
            'thumbnail': submission.thumbnail,
            'sort_method': 'top_all_time'
        })

    print("\nFetching top posts for the past year...")
    for submission in tqdm(subreddit.top(limit=10, time_filter="year"), desc="Fetching top posts (year)"):
        all_posts.append({
            'subreddit': subreddit_name,
            'id': submission.id,
            'title': submission.title,
            'selftext': submission.selftext,
            'created_utc': submission.created_utc,
            'score': submission.score,
            'url': submission.url,
            'thumbnail': submission.thumbnail,
            'sort_method': 'top_year'
        })

    # 3. Fetch posts using 'hot' sorting
    print("\nFetching hot posts...")
    for submission in tqdm(subreddit.hot(limit=10), desc="Fetching hot posts"):
        all_posts.append({
            'subreddit': subreddit_name,
            'id': submission.id,
            'title': submission.title,
            'selftext': submission.selftext,
            'created_utc': submission.created_utc,
            'score': submission.score,
            'url': submission.url,
            'thumbnail': submission.thumbnail,
            'sort_method': 'hot'
        })

    # 4. Fetch controversial posts
    print("\nFetching controversial posts...")
    for submission in tqdm(subreddit.controversial(limit=10), desc="Fetching controversial posts"):
        all_posts.append({
            'subreddit': subreddit_name,
            'id': submission.id,
            'title': submission.title,
            'selftext': submission.selftext,
            'created_utc': submission.created_utc,
            'score': submission.score,
            'url': submission.url,
            'thumbnail': submission.thumbnail,
            'sort_method': 'controversial'
        })

    # 5. Fetch rising posts
    print("\nFetching rising posts...")
    for submission in tqdm(subreddit.rising(limit=10), desc="Fetching rising posts"):
        all_posts.append({
            'subreddit': subreddit_name,
            'id': submission.id,
            'title': submission.title,
            'selftext': submission.selftext,
            'created_utc': submission.created_utc,
            'score': submission.score,
            'url': submission.url,
            'thumbnail': submission.thumbnail,
            'sort_method': 'rising'
        })

# Convert the list of posts into a pandas DataFrame
df = pd.DataFrame(all_posts)

# Save the DataFrame to a CSV file
df.to_csv("Full Dataset (Raw).csv", index=False)