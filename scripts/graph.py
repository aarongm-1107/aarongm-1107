import json, os, urllib.request

q = """query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{
totalContributions weeks{contributionDays{contributionLevel weekday}}}}}}"""
req = urllib.request.Request(
    "https://api.github.com/graphql",
    json.dumps({"query": q, "variables": {"u": os.environ["GH_USER"]}}).encode(),
    {"Authorization": "bearer " + os.environ["GH_TOKEN"]})
cal = json.load(urllib.request.urlopen(req))["data"]["user"]["contributionsCollection"]["contributionCalendar"]
colors = {"NONE": "#121a3d", "FIRST_QUARTILE": "#27408f", "SECOND_QUARTILE": "#3b6fe0",
          "THIRD_QUARTILE": "#7c4dff", "FOURTH_QUARTILE": "#c06bff"}
cells = "".join(
    f'<rect x="{29 + w * 15}" y="{55 + d["weekday"] * 15}" width="12" height="12" rx="2" fill="{colors[d["contributionLevel"]]}"/>'
    for w, week in enumerate(cal["weeks"]) for d in week["contributionDays"])
svg = (
    '<svg xmlns="http://www.w3.org/2000/svg" width="850" height="200" viewBox="0 0 850 200" font-family="Consolas,monospace">'
    '<rect x="1" y="1" width="848" height="198" rx="12" fill="#070b1f" stroke="#3b4fd1"/>'
    '<text x="24" y="34" fill="#4cc9ff" font-size="18">&gt;_ git log --graph --oneline</text>'
    + cells +
    f'<text x="24" y="184" fill="#e6edff" font-size="15">{cal["totalContributions"]} contributions in the last year</text></svg>')
open("assets/graph.svg", "w").write(svg)
