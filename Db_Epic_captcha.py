import csv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import oracledb
from datetime import datetime
import requests
import json


oracledb.init_oracle_client()
conn = oracledb.connect(user='EPIC2024', password='LOCAL', dsn='120.138.9.15/ORCLSTAND')
cur = conn.cursor()

driver = webdriver.Chrome()
driver.maximize_window()

v_process_user = 'UDAY_1'

    
if (v_process_user == 'SYS_52_1'):
    start_sno = 1
    end_sno = 4000
elif (v_process_user == 'SYS_52_2'):
    start_sno = 4001
    end_sno = 8000
elif (v_process_user == 'SYS_52_3'):    
    start_sno = 8001
    end_sno = 12000
elif (v_process_user == 'UDAY_1'):    
    start_sno = 12001
    end_sno = 16000
elif (v_process_user == 'UDAY_2'):    
    start_sno = 16001
    end_sno = 20000
elif (v_process_user == 'UDAY_3'):    
    start_sno = 20001
    end_sno = 24000    
elif (v_process_user == 'DINESH_1'):    
    start_sno = 24001
    end_sno = 28000
elif (v_process_user == 'DINESH_2'):    
    start_sno = 28001
    end_sno = 32000
elif (v_process_user == 'DINESH_3'):    
    start_sno = 32001
    end_sno = 36000    
elif (v_process_user == 'SURESH_1'):    
    start_sno = 36001
    end_sno = 40000
elif (v_process_user == 'SURESH_2'):    
    start_sno = 40001
    end_sno = 45000

Sno = start_sno     

update_input = "UPDATE INPUT_EPIC_VALUES SET PROCESS_USER = NULL, PROCESS_STATUS = 0 \
            WHERE PROCESS_USER = '"+ v_process_user +"'"
cur.execute(update_input) 
conn.commit()

update_output = "UPDATE OUTPUT_EPIC_VALUES SET PROCESS_USER = NULL, PROCESS_STATUS = 0 \
                WHERE PROCESS_STATUS NOT IN (9) AND PROCESS_USER = '"+ v_process_user +"'"
cur.execute(update_output) 
conn.commit()

str_selectepic_number =    "SELECT SNO, I_EPIC_NUMBER  \
                            FROM OUTPUT_EPIC_VALUES \
                            WHERE     PROCESS_STATUS = 1 \
                            AND (SNO >= '"+ str(start_sno) +"' AND SNO <= '"+ str(end_sno) +"') \
                             ORDER BY SNO"  

cur.execute(str_selectepic_number)
res = cur.fetchall()

login_url = "https://electoralsearch.eci.gov.in/"


for row in res:
    v_EPICVAL = row[1]        

    max_attempts = 5
    attempts = 0
    login_successful = False

    while attempts < max_attempts and not login_successful:
        try:
            driver.get(login_url)

            Epic_Search = driver.find_element(By.XPATH, '/html/body/div/div[2]/div/div[2]/div[2]/p')
            Epic_Search.click()

            WebDriverWait(driver, 2).until(EC.visibility_of_element_located((By.XPATH, "/html/body/div/div[2]/div/div[3]/div[2]/div[2]/div[1]/div[1]/div[2]/div/input")))


            Epic_id = driver.find_element(By.XPATH, "/html/body/div/div[2]/div/div[3]/div[2]/div[2]/div[1]/div[1]/div[2]/div/input")
            Epic_id.clear()
            Epic_id.send_keys(v_EPICVAL)

            WebDriverWait(driver, 2).until(EC.visibility_of_element_located((By.XPATH, "/html/body/div/div[2]/div/div[3]/div[2]/div[2]/div[1]/div[2]/div[2]/div/select")))


            drpstate = Select(driver.find_element(By.XPATH, "/html/body/div/div[2]/div/div[3]/div[2]/div[2]/div[1]/div[2]/div[2]/div/select"))
            drpstate.select_by_value("S01")

            WebDriverWait(driver, 2).until(EC.visibility_of_element_located((By.XPATH, "/html/body/div/div[2]/div/div[3]/div[3]/div[1]/div/div[1]/div/img")))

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

            out_val = text_value.replace("\\(","").replace("\\)","").replace("\\times","x").replace(" ", "")


            Enter_Captcha = driver.find_element(By.XPATH, "/html/body/div/div[2]/div/div[3]/div[3]/div[1]/div/div[2]/div[2]/div/input")
            Enter_Captcha.clear()
            Enter_Captcha.send_keys(out_val)

            Search_button = driver.find_element(By.XPATH, '/html/body/div/div[2]/div/div[3]/div[3]/div[2]/button[1]')
            Search_button.click()
            WebDriverWait(driver, 1).until(EC.visibility_of_element_located((By.XPATH, "/html/body/div/div[2]/div/div[4]/table/tbody/tr/td[2]")))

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

            Chk_epicnumberExists = "SELECT COUNT (1) AS CNT_EXISTS \
                                FROM OUTPUT_EPIC_VALUES \
                                WHERE O_EPIC_NUMBER = '" + v_EPICVAL + "'"
            cur.execute(Chk_epicnumberExists) # Execute an statement
            res_exists = cur.fetchall()

            for rw in res_exists:
                v_epicexist = rw[0]  

                if (v_epicexist == 0):
                    del_epic = "DELETE FROM OUTPUT_EPIC_VALUES WHERE I_EPIC_NUMBER = '"+ v_EPICVAL +"' "                    
                    cur.execute(del_epic) # Execute an statement
                    conn.commit()


                    insert_epic = \
                    "INSERT INTO OUTPUT_EPIC_VALUES (SNO, I_EPIC_NUMBER, O_EPIC_NUMBER, NAME, \
                    AGE, RELATIVE_NAME, STATE, DISTRICT, ASSEMBLY_CONSTITUENCY, PART, POLLING_STATION,  PART_SERIAL_NUMBERPART, EPIC_VALIDSTATUS, PROCESS_USER, PROCESS_STATUS  \
                    ) \
                    VALUES ('"+ str(Sno) +"', '"+ v_EPICVAL +"','"+ Epic_Number_Val +"', '"+ v_Name_Val +"', '"+ Age_Val +"','"+ v_Relative_Name_Val +"', '"+ State_Val +"', \
                    '"+ District_Val +"', '"+ Assembly_Constituency_Val +"', '"+ Part_Val +"', '"+ Polling_Station_Val +"', '"+ str(Part_Serial_NumberPart_Val)+"', \
                    1, '"+ v_process_user +"', 9)"
                    
                    cur.execute(insert_epic) # Execute an INSERT statement
                    conn.commit() # Commit the changes to the database

                    update_regStatus = "UPDATE INPUT_EPIC_VALUES SET PROCESS_USER = '"+ v_process_user +"',PROCESS_STATUS = '9' WHERE EPIC_NUMBER = '"+ v_EPICVAL+"'"
                    cur.execute(update_regStatus) # Execute an UPDATE statement
                    conn.commit() # Commit the changes to the database
                else:
                    del_epic = "DELETE FROM OUTPUT_EPIC_VALUES WHERE I_EPIC_NUMBER = '"+ v_EPICVAL +"' "                    
                    cur.execute(del_epic) # Execute an statement
                    conn.commit()


                    insert_epic = \
                    "INSERT INTO OUTPUT_EPIC_VALUES (SNO, I_EPIC_NUMBER, O_EPIC_NUMBER, NAME, \
                    AGE, RELATIVE_NAME, STATE, DISTRICT, ASSEMBLY_CONSTITUENCY, PART, POLLING_STATION,  PART_SERIAL_NUMBERPART, EPIC_VALIDSTATUS, PROCESS_USER, PROCESS_STATUS  \
                    ) \
                    VALUES ('"+ str(Sno) +"', '"+ v_EPICVAL +"','"+ Epic_Number_Val +"', '"+ v_Name_Val +"', '"+ Age_Val +"','"+ v_Relative_Name_Val +"', '"+ State_Val +"', \
                    '"+ District_Val +"', '"+ Assembly_Constituency_Val +"', '"+ Part_Val +"', '"+ Polling_Station_Val +"', '"+ str(Part_Serial_NumberPart_Val)+"', \
                    1, '"+ v_process_user +"', 9)"
                    
                    cur.execute(insert_epic) # Execute an INSERT statement
                    conn.commit() # Commit the changes to the database

                    update_regStatus = "UPDATE INPUT_EPIC_VALUES SET PROCESS_USER = '"+ v_process_user +"',PROCESS_STATUS = '9' WHERE EPIC_NUMBER = '"+ v_EPICVAL+"'"
                    cur.execute(update_regStatus) # Execute an UPDATE statement
                    conn.commit() # Commit the changes to the database
            Sno += 1

        except Exception:

            del_epic = "DELETE FROM OUTPUT_EPIC_VALUES WHERE I_EPIC_NUMBER = '"+ v_EPICVAL +"' "                    
            cur.execute(del_epic) # Execute an statement
            conn.commit()
            
            insert_invalidepic = \
            "INSERT INTO OUTPUT_EPIC_VALUES (SNO, I_EPIC_NUMBER, O_EPIC_NUMBER, NAME, \
            AGE, RELATIVE_NAME, STATE, DISTRICT, ASSEMBLY_CONSTITUENCY, PART, POLLING_STATION, PART_SERIAL_NUMBERPART, EPIC_VALIDSTATUS, PROCESS_USER, PROCESS_STATUS  \
            ) \
            VALUES ('"+ str(Sno) +"', '"+ v_EPICVAL +"','', '', '','', '', \
            '', '', '', '', '', 2, '"+ v_process_user +"', 1)"
            
            cur.execute(insert_invalidepic) # Execute an INSERT statement
            conn.commit() # Commit the changes to the database

            update_regStatus = "UPDATE INPUT_EPIC_VALUES SET PROCESS_USER = '"+ v_process_user +"',PROCESS_STATUS = '1' WHERE EPIC_NUMBER = '"+ v_EPICVAL+"'"
            cur.execute(update_regStatus) # Execute an UPDATE statement
            conn.commit() # Commit the changes to the database
            
            Sno += 1

driver.quit()
cur.close()
conn.close()
