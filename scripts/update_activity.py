"""Render GitHub's real contribution calendar as a local PNG; never invent data."""
import json
import os
from pathlib import Path
from urllib.request import Request, urlopen
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parents[1] / 'assets' / 'activity.png'
QUERY = '''query($login: String!) { user(login: $login) { contributionsCollection { contributionCalendar { totalContributions weeks { contributionDays { date weekday contributionCount contributionLevel } } } } } }'''
COLORS = {'NONE':'#12271b','FIRST_QUARTILE':'#205e34','SECOND_QUARTILE':'#2b9843','THIRD_QUARTILE':'#44cf4a','FOURTH_QUARTILE':'#71ff46'}

def font(size, bold=False):
    name = 'DejaVuSansMono-Bold.ttf' if bold else 'DejaVuSansMono.ttf'
    try:
        return ImageFont.truetype(name, size)
    except OSError:
        return ImageFont.load_default(size=size)

def render(calendar=None):
    im = Image.new('RGB', (1200, 290), '#050d09')
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((10, 10, 1189, 279), radius=14, outline='#245837', width=2)
    d.text((34, 25), '$ git activity --last-year', font=font(20, True), fill='#71ff46')
    if calendar is None:
        d.text((34, 89), 'AWAITING FIRST SYNC', font=font(34, True), fill='#d9ffe4')
        d.text((34, 153), 'Run the GitHub Actions workflow to load real contribution data.', font=font(20), fill='#88ac93')
        d.text((34, 214), 'No activity data has been fabricated.', font=font(18), fill='#88ac93')
    else:
        weeks = calendar['weeks']
        d.text((34, 60), f"{calendar['totalContributions']:,} contributions in the last year", font=font(25, True), fill='#d9ffe4')
        x0, y0, pitch = 70, 125, min(20, 1090 // max(1,len(weeks)))
        last_month = None
        last_label_index = -10
        for i, week in enumerate(weeks):
            for day in week['contributionDays']:
                date = day['date']
                month = date[:7]
                if month != last_month and i-last_label_index >= 4:
                    from datetime import date as Date
                    d.text((x0+i*pitch, 102), Date.fromisoformat(date).strftime('%b'), font=font(12), fill='#88ac93')
                    last_label_index = i
                last_month = month
                x, y = x0+i*pitch, y0+day['weekday']*17
                d.rounded_rectangle((x,y,x+pitch-4,y+13), radius=3, fill=COLORS.get(day['contributionLevel'], COLORS['NONE']))
        for j, label in [(1,'Mon'),(3,'Wed'),(5,'Fri')]:
            d.text((28,y0+j*17), label, font=font(12), fill='#88ac93')
        d.text((34, 252), 'SOURCE: GITHUB GRAPHQL  //  DAILY SYNC', font=font(13), fill='#88ac93')
    im.save(OUT, optimize=True)

def main():
    token = os.environ['GH_TOKEN']
    login = os.environ.get('GITHUB_PROFILE_LOGIN', 'zakaryahari')
    req = Request('https://api.github.com/graphql', data=json.dumps({'query':QUERY,'variables':{'login':login}}).encode(), headers={'Authorization':f'Bearer {token}','Content-Type':'application/json','User-Agent':'github-profile-activity'})
    with urlopen(req, timeout=30) as res:
        payload = json.load(res)
    if payload.get('errors') or not payload.get('data',{}).get('user'):
        raise RuntimeError(f"GitHub GraphQL could not fetch contributions: {payload.get('errors')}")
    render(payload['data']['user']['contributionsCollection']['contributionCalendar'])

if __name__ == '__main__':
    main()
