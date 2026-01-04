from pages.feature_page import FeaturePage

def test_p11_google_search_trends(page):
    feature = FeaturePage(page)
    feature.open('https://www.google.com')
    feature.search('ai trends 2025')
    feature.wait_for_results()
    feature.screenshot('result.png')