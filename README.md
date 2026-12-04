# CivicSphere — Government Certificate Guidance Portal

Problem statement: **Technology-Enabled Citizen Awareness and Empowerment**

## Features
- Responsive homepage and certificate directory
- Search and category filtering
- Individual certificate guides with purpose, eligibility, document list and steps
- Official Maharashtra Aaple Sarkar portal link
- About, FAQ and feedback pages
- Feedback saved locally to `data/feedback.json`
- Flask + HTML + CSS; no JavaScript framework or database required

## Run on Windows
```powershell
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000 and keep the terminal running.

## Important
This is an independent student project, not a government website. The certificate information is general starter content. Verify all eligibility rules, documents, fees, timelines and official links with the relevant authority before public use. The sample portal link is Maharashtra Aaple Sarkar. Before deployment, replace the development `secret_key`, turn off debug mode and do not upload private data or credentials.
