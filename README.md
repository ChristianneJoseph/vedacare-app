# VedaCare — Full-Stack Patient Reviews & Doctor Directory

Ready for **Visual Studio Code**, **GitHub**, **Supabase (PostgreSQL)**, and **Render**.

## Setup Steps
1. **VS Code**: Extract the archive, open `vedacare-app` in VS Code, create a virtual environment (`python -m venv venv`), install packages (`pip install -r requirements.txt`), and run `python app.py`.
2. **Supabase**: Run `schema.sql` in your Supabase SQL Editor, copy your PostgreSQL connection URI, and create a `.env` file with `DATABASE_URL=...`.
3. **GitHub & Render**: Push the project to GitHub and deploy on Render using `render.yaml` (`gunicorn app:app`), adding `DATABASE_URL` in Render's Environment Variables.
