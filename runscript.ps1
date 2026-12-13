write-host "=================================="
write-host "Cloning the repo....."
write-host "=================================="
it clone https://github.com/simaon78ifrac-del/productManagmentSystem.git

write-host "OK✅"

cd productManagmentSystem

write-host "=================================="
write-host "Creating Virtual Enviroment....."
write-host "=================================="
py -m venv .venv
.venv/Scripts/Activate.ps1

write-host "OK✅"

write-host "=================================="
write-host "Installing reqiurements....."
write-host "=================================="
pip install -r requirements.txt

write-host "OK✅"

write-host "=================================="
write-host "Starting Docker Engine & Container....."
write-host "=================================="
docker desktop start
docker start sql_container
write-host "OK✅"

write-host "=================================="
write-host "Starting the server....."
write-host "=================================="
uvicorn server:app --reload
write-host "OK✅"


write-host "=================================="
write-host "Now to run me use UI Swagger in.."
write-host "http://127.0.0.1:8000/docs"
write-host "=================================="


