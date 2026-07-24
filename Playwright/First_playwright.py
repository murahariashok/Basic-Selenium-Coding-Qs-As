from playwright.sync_api import Page

def pytest_runtest_makereport(__multicall__, item, call,page:Page):
    page.goto("https://www.facebook.com/") #lauching the browser
    expect(page).to_have_url("https://www.facebook.com/")
