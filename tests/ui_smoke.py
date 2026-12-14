import os
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

def check_layout(page):
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth + 1'), 'Horizontal overflow'

def run(page, base):
    page.goto(base+'/index.html?demo=1',wait_until='networkidle')
    expect(page.locator('.product-card')).to_have_count(4)
    assert page.locator('.product-card img').evaluate_all('(images)=>images.every(i=>i.complete&&i.naturalWidth>0)')
    page.locator('.product-photo').first.click()
    expect(page.locator('#product-dialog')).to_be_visible()
    page.get_by_role('button',name='Add to your bag').click()
    expect(page.locator('#cart-count')).to_have_text('1')
    page.get_by_role('link',name='Your bag').click()
    expect(page.locator('.cart-row')).to_have_count(1)
    expect(page.locator('#subtotal')).to_have_text('$849.00')
    page.get_by_role('link',name='Review order').click()
    page.get_by_role('button',name='Place order').click()
    expect(page.locator('#notice')).to_contain_text('No order was sent')
    expect(page.locator('#cart-count')).to_have_text('0')
    page.goto(base+'/index.html?demo=1',wait_until='networkidle')
    page.get_by_role('button',name='Stay connected').click()
    expect(page.locator('.product-card')).to_have_count(1)
    page.locator('#search').fill('not-a-product')
    expect(page.locator('.product-card')).to_have_count(0)
    expect(page.locator('.empty')).to_contain_text('No products match')
    page.goto(base+'/login.html?demo=1')
    page.get_by_label('Email address').fill('demo@example.com')
    page.get_by_label('Password',exact=True).fill('sample-password')
    page.get_by_role('button',name='Sign in').click()
    expect(page.locator('.form-error')).to_contain_text('portfolio demo')
    for width in [360,390,768,1440]:
        page.set_viewport_size({'width':width,'height':900})
        for path in ['index.html?demo=1','login.html?demo=1','cart.html?demo=1']:
            page.goto(base+'/'+path,wait_until='networkidle');check_layout(page)


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH', '/usr/bin/chromium'), headless=True, args=['--no-sandbox'])
        page = browser.new_page(viewport={'width':1440,'height':1000})
        errors=[]
        page.on('pageerror', lambda error: errors.append(str(error)))
        run(page, os.environ.get('BASE_URL', 'http://127.0.0.1:8771'))
        assert not errors, errors
        browser.close()

if __name__ == '__main__':
    main()
