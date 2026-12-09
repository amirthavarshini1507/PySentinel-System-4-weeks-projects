
from datetime import datetime
from html import escape


def generate_status_page(results, filename="status.html"):

    last_checked = datetime.now().strftime(
        "%d %b %Y | %I:%M:%S %p"
    )

    total = len(results)
    online = sum(1 for item in results if item["is_up"])
    offline = total - online

    uptime = (online / total * 100) if total else 0

    rows = ""

    for item in results:

        is_up = item["is_up"]

        status = "Operational" if is_up else "Down"
        status_class = "up" if is_up else "down"

        code = item["status_code"] or "N/A"
        response = item["response_time"]

        rows += f"""
        <tr>
            <td>
                <strong>{escape(str(item['name']))}</strong>
                <div class="url">{escape(str(item['url']))}</div>
            </td>

            <td>{code}</td>

            <td>
                <span class="status {status_class}">
                    <span class="dot"></span>
                    {status}
                </span>
            </td>

            <td>{response} sec</td>
            <td>{last_checked}</td>
        </tr>
        """

    if not rows:
        rows = """
        <tr>
            <td colspan="5">No monitoring results available.</td>
        </tr>
        """

    html = f"""
    <!DOCTYPE html>
    <html lang="en">

    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">

        <meta http-equiv="refresh" content="60">

        <title>PySentinel | Monitoring Dashboard</title>

        <style>

            * {{
                box-sizing: border-box;
                margin: 0;
                padding: 0;
            }}

            body {{
                font-family: Arial, sans-serif;
                background: #0b1120;
                color: #e2e8f0;
                padding: 30px;
            }}

            .container {{
                max-width: 1250px;
                margin: auto;
            }}

            header {{
                display: flex;
                justify-content: space-between;
                align-items: center;
                flex-wrap: wrap;
                gap: 15px;
                margin-bottom: 35px;
            }}

            .brand {{
                font-size: 25px;
                font-weight: bold;
                color: white;
            }}

            .brand span {{
                color: #38bdf8;
            }}

            .live {{
                background: #12352c;
                color: #4ade80;
                padding: 10px 16px;
                border-radius: 20px;
                font-size: 13px;
            }}

            .heading {{
                margin-bottom: 25px;
            }}

            .heading h1 {{
                font-size: 30px;
                margin-bottom: 8px;
            }}

            .heading p {{
                color: #94a3b8;
            }}

            .cards {{
                display: grid;
                grid-template-columns:
                    repeat(auto-fit, minmax(190px, 1fr));
                gap: 18px;
                margin-bottom: 30px;
            }}

            .card {{
                background: #151f32;
                border: 1px solid #263449;
                border-radius: 14px;
                padding: 24px;
            }}

            .card p {{
                color: #94a3b8;
                font-size: 14px;
                margin-bottom: 15px;
            }}

            .card h2 {{
                font-size: 32px;
            }}

            .blue {{ color: #38bdf8; }}
            .green {{ color: #4ade80; }}
            .red {{ color: #f87171; }}
            .white {{ color: white; }}

            .panel {{
                background: #151f32;
                border: 1px solid #263449;
                border-radius: 14px;
                padding: 24px;
                margin-bottom: 25px;
            }}

            .panel h2 {{
                font-size: 19px;
                margin-bottom: 20px;
            }}

            .table-wrapper {{
                overflow-x: auto;
            }}

            table {{
                width: 100%;
                border-collapse: collapse;
                min-width: 700px;
            }}

            th {{
                color: #94a3b8;
                text-align: left;
                font-size: 12px;
                text-transform: uppercase;
                padding: 15px;
                border-bottom: 1px solid #334155;
            }}

            td {{
                padding: 18px 15px;
                border-bottom: 1px solid #263449;
                font-size: 13px;
            }}

            .url {{
                color: #64748b;
                margin-top: 6px;
                font-size: 12px;
            }}

            .status {{
                display: inline-flex;
                align-items: center;
                gap: 7px;
                padding: 7px 11px;
                border-radius: 20px;
                font-size: 12px;
            }}

            .up {{
                background: #12352c;
                color: #4ade80;
            }}

            .down {{
                background: #451f29;
                color: #f87171;
            }}

            .dot {{
                width: 7px;
                height: 7px;
                border-radius: 50%;
                background: currentColor;
            }}

            .progress {{
                height: 9px;
                background: #263449;
                border-radius: 10px;
                overflow: hidden;
                margin-top: 18px;
            }}

            .progress-bar {{
                height: 100%;
                width: {uptime:.2f}%;
                background: #38bdf8;
                border-radius: 10px;
            }}

            .footer {{
                text-align: center;
                color: #64748b;
                font-size: 12px;
                padding: 20px;
            }}

            @media(max-width: 600px) {{
                body {{
                    padding: 16px;
                }}

                .heading h1 {{
                    font-size: 24px;
                }}
            }}

        </style>
    </head>

    <body>

        <div class="container">

            <header>
                <div class="brand">
                    Py<span>Sentinel</span>
                </div>

                <div class="live">
                    ● MONITORING ACTIVE
                </div>
            </header>

            <section class="heading">
                <h1>Monitoring Overview</h1>
                <p>Website performance and availability dashboard</p>
            </section>

            <section class="cards">

                <div class="card">
                    <p>Total Monitors</p>
                    <h2 class="blue">{total}</h2>
                </div>

                <div class="card">
                    <p>Operational</p>
                    <h2 class="green">{online}</h2>
                </div>

                <div class="card">
                    <p>Down</p>
                    <h2 class="red">{offline}</h2>
                </div>

                <div class="card">
                    <p>Current Check Success</p>
                    <h2 class="white">{uptime:.2f}%</h2>
                </div>

            </section>

            <section class="panel">

                <h2>Availability Overview</h2>

                <p style="color:#94a3b8;font-size:14px;">
                    Successful checks in the latest monitoring round
                </p>

                <div class="progress">
                    <div class="progress-bar"></div>
                </div>

                <p style="margin-top:12px;color:#38bdf8;">
                    {uptime:.2f}% successful
                </p>

            </section>

            <section class="panel">

                <h2>Monitored Websites</h2>

                <div class="table-wrapper">

                    <table>

                        <thead>
                            <tr>
                                <th>Website</th>
                                <th>HTTP Code</th>
                                <th>Status</th>
                                <th>Response Time</th>
                                <th>Last Checked</th>
                            </tr>
                        </thead>

                        <tbody>
                            {rows}
                        </tbody>

                    </table>

                </div>

            </section>

            <div class="footer">
                PySentinel Monitoring System |
                Automatically refreshed every 60 seconds
                <br><br>
                Last Updated: {last_checked}
            </div>

        </div>

    </body>
    </html>
    """

    with open(filename, "w", encoding="utf-8") as file:
        file.write(html)

    return filename
