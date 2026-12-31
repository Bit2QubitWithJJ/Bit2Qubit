# Bit2Qubit · Inside TLS 01

Jijo John’s interactive explanation of a browser request and response. Choose a product and press Enter or Play. Compare the DNS lookup with the HTTP request for the other product. All exchanges are simulated. No database, API keys or external assets are required.

## Publish free on Streamlit Community Cloud

1. Extract the ZIP. Create a new repository at https://github.com/new. Choose Public if you want both the code and the app to be public.
2. Upload app.py and requirements.txt to the root of the repository using Add file → Upload files. Commit the changes to main. You can also include .streamlit/config.toml for the theme, README.md and test_app.py. Do not upload the ZIP in place of the extracted files.
3. Go to https://share.streamlit.io and connect GitHub. Choose Create app and deploy from GitHub. Select your repository, branch main and file path app.py.
4. Choose an available subdomain, for example bit2qubit-inside-tls. Choose Python 3.12 under Advanced settings to match the tested environment. Click Deploy.
5. Check the app’s sharing settings and open its URL in a private window before posting to LinkedIn. If the app has slept after 12 hours without traffic, wake it up before sharing.

[Deployment guide](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy) · [Hosting limits](https://docs.streamlit.io/deploy/streamlit-community-cloud/manage-your-app)

## Run locally

From the extracted folder, with Python 3.12 installed, run the following in a terminal.

```sh
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

To run the optional Streamlit tests, use `python test_app.py`.
