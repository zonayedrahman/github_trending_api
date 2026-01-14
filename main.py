import cmd
import argparse
import shlex

import requests


from datetime import datetime, timedelta

def since_date(duration):

    now = datetime.now()

    mapping = {
        'day' : 1,
        'week' : 7,
        'month' : 30,
        'year' : 365
    }

    days = mapping[duration]

    return (now - timedelta(days=days)).strftime("%Y-%m-%d")



def fetch_trending_repos(duration='month', limit=10):

    since = since_date(duration)

    url = "https://api.github.com/search/repositories"
    
    params = {
        "q": f"created:>{since}",
        "sort": "stars",
        "order": "desc",
        "per_page": min(limit, 100),
    }

    headers = {
        "Accept": "application/vnd.github+json",
    }

    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()

    return response.json()["items"]


class GitHubTrendingAPI(cmd.Cmd):
    intro = 'Welcome to the turtle shell.   Type help or ? to list commands.\n'
    prompt = 'trending-repos '
    file = None


    def default(self, line):
        
        parser = argparse.ArgumentParser(
            prog="tmdb",
            description="TMDB interactive CLI"
        )

        parser.add_argument('--duration', choices=['day', 'week', 'month', 'year'], required=False,help="Trending duration", default='month')

        parser.add_argument('--limit', type=int, help='fetch only the top --limit-- number of repos', default=True)

        try:
            args = parser.parse_args(shlex.split(line))

            repos = fetch_trending_repos(
            duration=args.duration,
            limit=args.limit
            )

            for i, repo in enumerate(repos, start=1):
                print(
                    f"{i}. {repo['full_name']} ⭐ {repo['stargazers_count']}\n"
                    f"   {repo['html_url']}\n"
                    f"   {repo['description']}\n"
                )
            




        except SystemExit:
            # Prevent argparse from exiting the shell
            print('bad input')
            pass


    def do_bye(self, line):
        'Exits the program'
        print('Thank you for using the github trending api')
        return True

    def do_quit(self, line):
        'Quits the program'
        print('Thank you for using the github trending api')
        return True
    
    def do_EOF(self, line):
        'Ends program'
        print('Thank you for using the github trending api')
        return True

if __name__ == "__main__":
    
    api = GitHubTrendingAPI()
    api.cmdloop()
