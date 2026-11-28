# CineCue private course demo

CineCue runs on Streamlit Community Cloud with Neon PostgreSQL for CineCue accounts.
The [course repository](https://github.com/zaeem886/cinecue) contains the research notebooks.

1. Create a Neon **Free** PostgreSQL project. Copy the direct connection string.
   Store it in a local ignored `.env` file as `DATABASE_URL` and apply the checked-in
   Prisma migration from the deployment checkout with `npm ci` and `npm run db:migrate`.
   Retain `sslmode=require` from the Neon connection string.
2. In Streamlit Community Cloud, link GitHub, create an app from this **private**
   repository, use branch `main` and entry point `cloud_app.py`, and select Python 3.12.
   Confirm the app's sharing setting is **Only specific people can view this app**.
3. Enter the two values below in the app's **Advanced settings → Secrets**.
   Use a fine-grained GitHub token with read-only Contents access to
   `ahmedsaalman/cinecue-models`. Keep both values out of source and chat.

   ```toml
   DATABASE_URL = "postgresql://USER:PASSWORD@HOST/DATABASE?sslmode=require"
   GITHUB_TOKEN = "github_pat_REPLACE_IN_THE_DASHBOARD"
   ```

4. Open the deployed URL and check for **MovieLens 32M · 9,000 movies**.
   Sign up with two test accounts, give them different likes and watchlists,
   and check that each profile and its recommendations are restored after logging
   back in. Invite authorized course viewers through the app's Sharing settings.

The first restart can take several minutes. The app downloads the pinned 32M model
from the private release and verifies SHA-256 before loading it. If the host sleeps
or restarts, the database retains account data. The model may need to download again.
