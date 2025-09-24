import csv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from datetime import datetime
import requests
import json


driver = webdriver.Chrome()
driver.maximize_window()

login_url = "https://electoralsearch.eci.gov.in/"

current_dateTime = datetime.now()

filename_datetime = str(current_dateTime.day) + str(current_dateTime.month) + str(current_dateTime.year) + str(current_dateTime.hour) + str(current_dateTime.minute)

outputfilename = "VotersApplicationStatus_"+filename_datetime+".csv"

with open(outputfilename, "a", newline="") as csvfile:
    csv_writer = csv.writer(csvfile)
    csv_writer.writerow(["Sno", "Epic_Number", "Name", "Age", "Relative_Name", "State", "District", "Assembly_Constituency", "Part", "Polling_Station", "Part_Serial_NumberPart"])

with open('uday_1.csv', 'r') as csv_file:
    csv_reader = csv.DictReader(csv_file)
    Sno = 1  

    for column in csv_reader:
        EPICVAL = column['EPICVAL']
        
        driver.get(login_url)

        try:
            time.sleep(1)

            Epic_Search = driver.find_element(By.XPATH, '/html/body/div/div[2]/div/div[2]/div[2]/p')
            Epic_Search.click()

            time.sleep(1)

            Epic_id = driver.find_element(By.XPATH, "/html/body/div/div[2]/div/div[3]/div[2]/div[2]/div[1]/div[1]/div[2]/div/input")
            Epic_id.clear()
            Epic_id.send_keys(EPICVAL)

            time.sleep(1)

            drpstate = Select(driver.find_element(By.XPATH, "/html/body/div/div[2]/div/div[3]/div[2]/div[2]/div[1]/div[2]/div[2]/div/select"))
            drpstate.select_by_value("S01")

            time.sleep(1)

            #Captcha Region
            src = driver.find_element(By.XPATH, "/html/body/div/div[2]/div/div[3]/div[3]/div[1]/div/div[1]/div/img")
            src_img = src.get_attribute("src")

            url = "https://api.mathpix.com/v3/text"

            payload = json.dumps({
            "src" : src_img
            })
            headers = {
            'app_id': 'pawanv_narayanagroup_com_119ebb',
            'app_key': '936fcbff6f0d824edd50',
            'Content-Type': 'application/json'
            }

            response = requests.request("POST", url, headers=headers, data=payload)

            json_string = response.text
            #print(json_string)

            data = json.loads(json_string)
            text_value = data["text"]

            #print(text_value)

            Enter_Captcha = driver.find_element(By.XPATH, "/html/body/div/div[2]/div/div[3]/div[3]/div[1]/div/div[2]/div[2]/div/input")
            Enter_Captcha.clear()
            Enter_Captcha.send_keys(text_value)

            Search_button = driver.find_element(By.XPATH, '/html/body/div/div[2]/div/div[3]/div[3]/div[2]/button[1]')
            Search_button.click()

            time.sleep(1)
        
            Epic_Number_Val = driver.find_element(By.XPATH, '/html/body/div/div[2]/div/div[4]/table/tbody/tr/td[2]').text
            
            Name_Val = driver.find_element(By.XPATH, '/html/body/div/div[2]/div/div[4]/table/tbody/tr/td[3]').text.split('\n')
            v_Name_Val = Name_Val[0]

            Age_Val = driver.find_element(By.XPATH, '/html/body/div/div[2]/div/div[4]/table/tbody/tr/td[4]').text

            Relative_Name_Val = driver.find_element(By.XPATH, '/html/body/div/div[2]/div/div[4]/table/tbody/tr/td[5]').text.split('\n')
            v_Relative_Name_Val = Relative_Name_Val[0]
            
            State_Val = driver.find_element(By.XPATH, '/html/body/div/div[2]/div/div[4]/table/tbody/tr/td[6]').text
            District_Val = driver.find_element(By.XPATH, '/html/body/div/div[2]/div/div[4]/table/tbody/tr/td[7]').text
            
            Assembly_Constituency_Val = driver.find_element(By.XPATH, '/html/body/div/div[2]/div/div[4]/table/tbody/tr/td[8]').text

            Part_Val = driver.find_element(By.XPATH, '/html/body/div/div[2]/div/div[4]/table/tbody/tr/td[9]').text
            Polling_Station_Val = driver.find_element(By.XPATH, '/html/body/div/div[2]/div/div[4]/table/tbody/tr/td[10]').text
            Part_Serial_NumberPart_Val = driver.find_element(By.XPATH, '/html/body/div/div[2]/div/div[4]/table/tbody/tr/td[11]').text

            with open(outputfilename, "a", newline="") as csvfile:
                csv_writer = csv.writer(csvfile)
                csv_writer.writerow([Sno, Epic_Number_Val, v_Name_Val, Age_Val, v_Relative_Name_Val, State_Val, District_Val, Assembly_Constituency_Val, Part_Val, Polling_Station_Val, Part_Serial_NumberPart_Val])
            Sno += 1
        except Exception:
           
            with open(outputfilename, "a", newline="") as csvfile:
                csv_writer = csv.writer(csvfile)
                csv_writer.writerow([Sno, EPICVAL, '', '', '', '', '', '', '', '', ''])
            Sno += 1

driver.quit()
