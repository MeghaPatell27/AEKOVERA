import gspread

gc = gspread.service_account(
    filename="service_account.json"
)

sheet = gc.open(
    "Aekovera Content Approval"
).sheet1

records = sheet.get_all_records()

latest = records[-1]

print("Latest Status:")
print(latest["Status"])