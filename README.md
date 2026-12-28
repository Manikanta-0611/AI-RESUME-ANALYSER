# AI Resume Analyser

![From PDF to role feedback · Python + Streamlit](docs/cover.svg)

Upload a text-based PDF or paste your résumé text and choose the job you’re applying for. The app reviews how clearly your résumé describes your skills and experience, suggests role-specific improvements, and prepares an editable Markdown rewrite.

**[Review the scoring code](main.py#L119) · [Dependencies](requirements.txt) · [Environment template](.env.example)**

## From PDF to feedback

1. **Choose the audience.** Set a target role and experience level. The role starts at *Full Stack Developer* and can be changed.
2. **Check the extraction.** Upload the PDF and inspect the plain text. If it’s empty, use a searchable PDF or run OCR first.
3. **Select Analyse Resume.** The app sends the extracted text and target profile to Groq. Separate prompts cover clarity, skills, experience, role fit, an audit and a rewritten résumé.
4. **Review the suggestions.** Download `Refined_Resume.md` for editing or `Resume_Analysis_Report.md` for the full review. Check every claim and number in the rewrite before using it.

> [!IMPORTANT]
> Groq receives résumé text during analysis. Remove contact information and any confidential details you don’t want to share. A fictional résumé works well for a first run.

## How the score works

The model supplies five sub-scores. Python combines them using fixed weights.

| Experience | Clarity | Skills | Role fit | ATS |
| ---: | ---: | ---: | ---: | ---: |
| 25% | 20% | 20% | 20% | 15% |

The score is a writing aid. Model judgments can vary between runs, and the result does not predict a hiring decision.

## Run locally

Use Python 3.11 or newer and a [Groq API key](https://console.groq.com/keys). From the repository root, create a virtual environment and activate it.

```sh
python -m venv .venv
```

Use `.\.venv\Scripts\Activate.ps1` in PowerShell or `source .venv/bin/activate` in Bash.

```sh
python -m pip install -r requirements.txt
python -m streamlit run main.py
```

Open [localhost:8501](http://localhost:8501). Enter the key in the sidebar or set `GROQ_API_KEY` in a local `.env` file. You can also set `GROQ_MODEL` to an entry in `MODEL_OPTIONS` in [main.py](main.py). Keep keys out of Git.

<details>
<summary>Configuration and troubleshooting</summary>

- Streamlit deployments can read the same values from secrets. [config.toml](.streamlit/config.toml) controls the theme.
- If a request fails, check that your key has access to the selected model. If a non-default model fails, the app retries with its configured default.
- For a busy port, use `python -m streamlit run main.py --server.port 8502`.

</details>

## License

MIT
