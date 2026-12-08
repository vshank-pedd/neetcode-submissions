from itertools import combinations

class Solution:
    def mostVisitedPattern(self, username: List[str], timestamp: List[int], website: List[str]) -> List[str]:
        seen = {}

        def help(websites: List[str]):
            # every 3-site pattern in order (not just consecutive), counted once per user
            for arr in set(combinations(websites, 3)):
                seen[arr] = seen.get(arr, 0) + 1

        # sort visits by user, then by time
        visits = sorted(zip(username, timestamp, website))

        # group each user's websites
        users = {}
        for name, t, site in visits:
            if name not in users:
                users[name] = []
            users[name].append(site)

        for sites in users.values():
            if len(sites) >= 3:
                help(sites)

        # highest count, ties broken alphabetically
        maxy = max(seen.values())
        best = [k for k, v in seen.items() if v == maxy]
        best.sort()
        return list(best[0])