# from selenium import webdriver
# from selenium.webdriver import ActionChains
# from selenium.webdriver.common.by import By
#
#
# driver=webdriver.Chrome()
# driver.maximize_window()
#
# driver.get(r"https://www.flipkart.com/electronics-july-goat-sale-store?fm=neo%2Fmerchandising&iid=M_9682d447-706e-42cb-bed3-a5899fd741ed_1_VMDN1VE1AUK9_MC.KCBBC8GGWR9V&otracker=hp_rich_navigation_4_1.navigationCard.RICH_NAVIGATION_Electronics_KCBBC8GGWR9V&otracker1=hp_rich_navigation_PINNED_neo%2Fmerchandising_NA_NAV_EXPANDABLE_navigationCard_cc_4_L0_view-all&cid=KCBBC8GGWR9V")
# action=ActionChains(driver)
#
# action.pause(2).perform()
#
# ele=driver.find_element(By.XPATH,'//span[text()="Electronics"]')
# action.move_to_element(ele)
# action.pause(2).perform()
#
# sam=driver.find_element(By.LINK_TEXT,"Samsung")
# action.move_to_element(sam).perform()
# action.pause(4)
# action.click(sam)
#
# action.pause(4).perform()
#
#
# meesho appln

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By


driver=webdriver.Chrome()
driver.maximize_window()

driver.get(r"https://www.meesho.com/?srsltid=AfmBOopoA7DCs5R9TFTaOdn5Akzqi8ucjCXuq_3EMThgfdZlH0s2SKCD")
action=ActionChains(driver)

action.pause(2).perform()

et=driver.find_element(By.XPATH,'//span[text()="Women Ethnic"]')
action.move_to_element(et)
action.pause(2).perform()

s=driver.find_element(By.LINK_TEXT,"Silk Sarees")
action.move_to_element(s).perform()
action.pause(4)
action.click(s)

action.pause(4).perform()




