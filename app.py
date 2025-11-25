from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
driver.get("https://www.linkedin.com/login")

print("🚀 Login manually within 45 seconds...")
WebDriverWait(driver, 45).until(EC.url_contains("/feed"))
print("🎯 Login successful!")

# Open Profile Page
driver.get("https://www.linkedin.com/in/")
time.sleep(4)

# Auto scroll until the experience section loads
for i in range(10):
    driver.execute_script("window.scrollBy(0, 600);")
    time.sleep(2)
    try:
        exp_section = driver.find_element(By.CSS_SELECTOR,
            "div._3626c15b _646c389b _07376d5f b958fd67 _0aab64e7 c5d1cc51 b622d91b _2f758db3 _845b74f9 _9bb48fcb"
        )
        print("EXP Section -----------------",exp_section)
        print("🔥 Experience section detected in scroll!")
        break
    except:
        continue

time.sleep(3)

exp_blocks = exp_section.find_elements(By.CSS_SELECTOR,
    "div[componentkey^='entity-collection-item']"
)

print(f"📌 Found {len(exp_blocks)} experience items")

experience_data = []

for blk in exp_blocks:
    try:
        title = blk.find_element(By.CSS_SELECTOR, "p.f006b8b2._7af7ea9c").text
    except:
        title = "NA"

    try:
        comp = blk.find_elements(By.CSS_SELECTOR, "p.f006b8b2._20c780ba")[0].text
    except:
        comp = "NA"

    try:
        duration = blk.find_element(By.XPATH, ".//p[contains(text(),'·')]").text
    except:
        duration = "NA"

    try:
        location = blk.find_elements(By.CSS_SELECTOR, "p.f006b8b2._20c780ba")[2].text
    except:
        location = "NA"

    experience_data.append({
        "title": title,
        "company": comp,
        "duration": duration,
        "location": location
    })

print("\n=== EXPERIENCE JSON ===")
for d in experience_data:
    print(d)
