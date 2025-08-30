from app.fetcher.browser import browser_context

if __name__ == "__main__":
    # Open browser headful, navigate to Yelp, solve captcha, press ENTER...
    with browser_context(interactive_bootstrap=True) as ctx:
        pass
