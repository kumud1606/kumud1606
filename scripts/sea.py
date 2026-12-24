"""Shared ocean background and bubbles for the profile cards."""
import re
def dress(svg):
    w,h=map(float,re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"',svg).groups())
    sea='<defs><linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0e6f78"/><stop offset="1" stop-color="#04263f"/></linearGradient></defs>'
    head=svg.index(">")+1
    svg=svg[:head]+sea+svg[head:].replace('fill="#0d1117"','fill="url(#sea)"',1)
    b="".join(f'<circle cx="{w*(i+.5)/9:.0f}" cy="{h-6}" r="{2+i%3}" fill="none" stroke="#d5fff4" opacity="0">'
      f'<animate attributeName="cy" values="{h-6};8" dur="{6+i%4}s" begin="{i*.7}s" repeatCount="indefinite"/>'
      f'<animate attributeName="opacity" values=".7;0" dur="{6+i%4}s" begin="{i*.7}s" repeatCount="indefinite"/></circle>' for i in range(9))
    return svg.replace("</svg>",b+"</svg>")
