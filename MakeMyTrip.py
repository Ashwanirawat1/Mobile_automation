from appium.webdriver import Remote
from appium.webdriver.common.appiumby import AppiumBy
from appium.options.android import UiAutomator2Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import time

# ---------------------- Capabilities ----------------------
caps = {
    "platformName": "Android",
    "appium:automationName": "UiAutomator2",
    "appium:deviceName": "sdk_gphone64_x86_64",
    "appium:udid": "emulator-5554",
    "appium:appPackage": "com.makemytrip",
    "appium:appActivity": "com.mmt.travel.app.home.ui.SplashActivity",
    "appium:autoGrantPermissions": True
}

options = UiAutomator2Options().load_capabilities(caps)

driver = Remote("http://localhost:4723", options=options)
wait = WebDriverWait(driver, 50)

# ---------------------- Helper: Skip Login / Popups ----------------------
def skip_popups():
    skip_ids = [
        "com.makemytrip:id/closeIcon",
        "com.makemytrip:id/skip",
        "com.makemytrip:id/tvSkip",
        "com.makemytrip:id/btnGotIt"
    ]
    for sid in skip_ids:
        try:
            wait.until(EC.element_to_be_clickable((AppiumBy.ID, sid))).click()
            time.sleep(1)
        except:
            pass

# ---------------------- Start Flow ----------------------
try:
    print(" Skipping popups...")
    time.sleep(3)  # Give UI time to load
    skip_popups()

    print(" Selecting Flights tab...")
    wait.until(
        EC.element_to_be_clickable(
            (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Flights")')
        )
    ).click()

    print("FROM City → Delhi...")
    wait.until(EC.element_to_be_clickable((AppiumBy.ID, "com.makemytrip:id/fromCity"))).click()
    search_box = wait.until(EC.element_to_be_clickable((AppiumBy.ID, "com.makemytrip:id/search_edit")))
    search_box.send_keys("Delhi")
    wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().textContains("Delhi")'))).click()

    print(" TO City → Mumbai...")
    wait.until(EC.element_to_be_clickable((AppiumBy.ID, "com.makemytrip:id/toCity"))).click()
    search_box = wait.until(EC.element_to_be_clickable((AppiumBy.ID, "com.makemytrip:id/search_edit")))
    search_box.send_keys("Mumbai")
    wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().textContains("Mumbai")'))).click()

    print(" Selecting first available date...")
    wait.until(
        EC.element_to_be_clickable(
            (AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().resourceId("com.makemytrip:id/dayContainer").enabled(true)')
        )
    ).click()

    print(" Searching flights...")
    wait.until(EC.element_to_be_clickable((AppiumBy.ID, "com.makemytrip:id/search_flights"))).click()

    # ---------------------- RESULTS → SELECT A FLIGHT ----------------------
    print(" Selecting first flight option...")
    first_flight = wait.until(
        EC.element_to_be_clickable(
            (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.makemytrip:id/rlflightMain")')
        )
    )
    first_flight.click()

    # ---------------------- FARE SUMMARY / REVIEW PAGE ----------------------
    print(" Clicking Book Now...")
    wait.until(
        EC.element_to_be_clickable(
            (AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().textContains("Book Now")')
        )
    ).click()

    # ---------------------- PASSENGER DETAILS → PAYMENT PAGE ----------------------
    print(" Navigating to Payment Options...")
    wait.until(
        EC.element_to_be_clickable(
            (AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().textContains("Continue")')
        )
    ).click()

    # If login screen comes again before payment:
    skip_popups()

    print(" Waiting for Payment Page...")
    payment_page = wait.until(
        EC.visibility_of_element_located(
            (AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().textContains("Payment Options")')
        )
    )

    print(" SUCCESS! Reached Payment Screen!")

except Exception as e:
    print(f" Error occurred: {e}")

finally:
    time.sleep(6)
    driver.quit()
