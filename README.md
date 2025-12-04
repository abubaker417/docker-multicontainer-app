# 1. created network
docker network create appnet

# 2. create build
docker build -t frontend frontend/.
docker build -t backend backend/.

# 3. run the container
docker run -td --network appnet --name backendapp backend
docker run -td --network appnet -p 5002:5001 --name frontendapp frontend

# 4. check in the browser
http://localhost:5002/ => you will get different jokes
