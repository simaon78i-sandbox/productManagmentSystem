function start-docker{
    write-host "=================================="
    write-host "     starting docker engine.."
    write-host "=================================="
    docker desktop start
}

function Start-DockerContainer{
    write-host "=================================="
    write-host "     runing mysql container       "
    write-host "=================================="
    docker run --name sql_container -v /my_database:/var/lib/mysql -e MYSQL_ROOT_PASSWORD=simaon78I# -d mysql:8.4
}

function Invoke-DockerExec{
    write-host "=================================="
    write-host "    executing mysql container     "
    write-host "=================================="
    docker exec -it sql_container mysql -u root -p
    

}

start-docker
run-docker-container

