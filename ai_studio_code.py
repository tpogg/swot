import os

from flask import Flask, render_template_string, request


app = Flask(__name__)

HTML = """
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>User Intelligence Suite</title>
  <style>
    :root {
      color-scheme: dark;
      --bg: #0e1117;
      --panel: #151a23;
      --line: #2a3341;
      --text: #f8fafc;
      --muted: #9ca3af;
      --cyan: #00d4ff;
      --green: #2d6a4f;
      --amber: #99582a;
      --blue: #2a6f97;
      --red: #9a031e;
    }
    body {
      margin: 0;
      background: var(--bg);
      color: var(--text);
      font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    }
    .shell { display: grid; grid-template-columns: 290px 1fr; min-height: 100vh; }
    aside { border-right: 1px solid var(--line); padding: 28px; background: #0b0f15; }
    main { padding: 32px; }
    h1, h2, h3 { margin: 0; }
    h1 { font-size: 28px; margin-bottom: 24px; }
    h2 { font-size: 18px; margin-bottom: 16px; }
    label { display: block; color: var(--muted); font-size: 13px; margin: 18px 0 6px; }
    input, textarea {
      width: 100%;
      box-sizing: border-box;
      border: 1px solid var(--line);
      background: var(--panel);
      color: var(--text);
      border-radius: 8px;
      padding: 11px 12px;
    }
    textarea { min-height: 130px; resize: vertical; }
    button {
      margin-top: 18px;
      border: 0;
      background: var(--cyan);
      color: #061018;
      border-radius: 8px;
      padding: 11px 14px;
      font-weight: 700;
      cursor: pointer;
    }
    .note {
      margin-top: 24px;
      padding: 12px;
      color: var(--muted);
      border: 1px solid var(--line);
      border-radius: 8px;
      line-height: 1.5;
      font-size: 13px;
    }
    .tabs { display: flex; gap: 8px; margin-bottom: 18px; }
    .tab { border: 1px solid var(--line); color: var(--muted); padding: 9px 12px; border-radius: 8px; }
    .tab.active { color: var(--text); border-color: var(--cyan); }
    .grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px; }
    .box {
      min-height: 220px;
      border: 1px solid var(--line);
      border-left: 5px solid;
      border-radius: 8px;
      padding: 20px;
      background: var(--panel);
    }
    .strength { border-left-color: var(--green); }
    .weakness { border-left-color: var(--amber); }
    .opportunity { border-left-color: var(--blue); }
    .threat { border-left-color: var(--red); }
    li { margin: 10px 0; color: #dbe4ee; }
    .chart { display: flex; align-items: end; gap: 8px; min-height: 230px; padding: 18px; border: 1px solid var(--line); border-radius: 8px; background: var(--panel); }
    .bar { flex: 1; min-width: 8px; background: var(--cyan); border-radius: 5px 5px 0 0; opacity: .85; }
    .stats { display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; margin-top: 16px; }
    .metric { border: 1px solid var(--line); border-radius: 8px; padding: 14px; background: var(--panel); }
    .metric span { color: var(--muted); font-size: 13px; }
    .metric strong { display: block; margin-top: 8px; font-size: 22px; }
    @media (max-width: 860px) {
      .shell { grid-template-columns: 1fr; }
      aside { border-right: 0; border-bottom: 1px solid var(--line); }
      .grid, .stats { grid-template-columns: 1fr; }
    }
  </style>
</head>
<body>
  <div class="shell">
    <aside>
      <h2>Recon Suite</h2>
      <form method="post">
        <label for="api_key">OpenAI API Key</label>
        <input id="api_key" name="api_key" type="password" autocomplete="off">
        <label for="target_user">Target Username</label>
        <input id="target_user" name="target_user" placeholder="e.g. CyberNinja99" value="{{ target_user }}">
        <label for="notes">Paste sample notes</label>
        <textarea id="notes" name="notes" placeholder="Optional text for future analysis"></textarea>
        <button type="submit">Update Preview</button>
      </form>
      <div class="note">Upload handling and live OpenAI calls should be added behind server-side authentication before public use.</div>
    </aside>

    <main>
      <h1>Identity Analysis: {{ target_user or "No User Selected" }}</h1>
      <div class="tabs">
        <div class="tab active">Data Ingestion</div>
        <div class="tab active">SWOT Dashboard</div>
        <div class="tab active">Behavioral Trends</div>
      </div>

      <section class="grid" aria-label="SWOT dashboard">
        <div class="box strength">
          <h3>Strengths</h3>
          <ul>
            <li>High technical proficiency in Python</li>
            <li>Consistent helpfulness in community logs</li>
            <li>Strong leadership traits in Discord</li>
          </ul>
        </div>
        <div class="box weakness">
          <h3>Weaknesses</h3>
          <ul>
            <li>Occasional aggressive tone in debates</li>
            <li>Frequent late-night posting patterns</li>
            <li>Repetitive use of informal slang</li>
          </ul>
        </div>
        <div class="box opportunity">
          <h3>Opportunities</h3>
          <ul>
            <li>Mentioned interest in AI security</li>
            <li>Strong network with industry influencers</li>
            <li>Potential for moderator roles</li>
          </ul>
        </div>
        <div class="box threat">
          <h3>Threats</h3>
          <ul>
            <li>Username appears in breach-monitoring notes</li>
            <li>Location details may be present in public posts</li>
            <li>Pattern may match a known public identity</li>
          </ul>
        </div>
      </section>

      <h2 style="margin-top: 28px;">Sentiment Trend</h2>
      <div class="chart" aria-label="Sentiment chart">
        {% for value in chart_values %}
          <div class="bar" style="height: {{ value }}%;"></div>
        {% endfor %}
      </div>
      <div class="stats">
        <div class="metric"><span>Post Volatility</span><strong>Medium</strong></div>
        <div class="metric"><span>Dominant Emotion</span><strong>Analytical</strong></div>
        <div class="metric"><span>Privacy Risk</span><strong>High</strong></div>
      </div>
    </main>
  </div>
</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def index():
    target_user = request.form.get("target_user", "") if request.method == "POST" else ""
    chart_values = [36, 54, 28, 58, 76, 32, 50, 46, 18, 36, 54, 62, 46, 32, 36, 58, 82, 46, 28, 50]
    return render_template_string(HTML, target_user=target_user.strip(), chart_values=chart_values)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "8501")))
