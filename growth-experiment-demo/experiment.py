"""Synthetic, no-outreach prototype for a B2B contact-data product lead magnet."""
from dataclasses import dataclass
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode
import csv
from pathlib import Path

@dataclass(frozen=True)
class Account:
    name: str
    employee_band: str
    outbound_team: bool
    crm_in_use: bool
    hiring_sales: bool
    current_data_gap: bool

SAMPLE = (
    Account('Sample SaaS A', '51-200', True, True, True, True),
    Account('Sample Agency B', '11-50', True, True, False, True),
    Account('Sample Services C', '201-500', True, True, True, False),
    Account('Sample Studio D', '1-10', False, False, False, True),
    Account('Sample Enterprise E', '501+', True, True, False, False),
)

def score(a):
    """Hypothesis, not a model trained on customers or measured conversion."""
    return (25 if a.employee_band in ('11-50', '51-200', '201-500') else 0) + 25*a.outbound_team + 20*a.crm_in_use + 15*a.hiring_sales + 15*a.current_data_gap

def ranked(accounts):
    return sorted(accounts, key=lambda a: (-score(a), a.name))

def campaign_url(url, content):
    s=urlsplit(url)
    if s.scheme not in ('http','https') or not s.netloc: raise ValueError('Absolute HTTP(S) URL needed')
    params=dict(parse_qsl(s.query,keep_blank_values=True))
    params.update(utm_source='portfolio_demo',utm_medium='organic',utm_campaign='outbound_data_quality_checklist',utm_content=content)
    return urlunsplit((s.scheme,s.netloc,s.path,urlencode(params),s.fragment))

def export(path):
    with open(path,'w',newline='',encoding='utf-8') as f:
        w=csv.writer(f); w.writerow(['synthetic_account','fit_score','priority','example_campaign_url'])
        for a in ranked(SAMPLE):
            n=score(a)
            w.writerow([a.name,n,'high' if n>=75 else 'medium' if n>=50 else 'low',campaign_url('https://example.com/checklist','fit_'+str(n))])

if __name__=='__main__':
    output=Path(__file__).with_name('sample_results.csv'); export(output)
    print(output.read_text())
