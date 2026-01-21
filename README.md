## Context

[1. Introduction to Docker](https://www.notion.so/1-Introduction-to-Docker-2ef80fbdd36d806d9ef9cd2c8698dd82?pvs=21) 

[1.1 What is a Docker?](https://www.notion.so/1-1-What-is-a-Docker-2e980fbdd36d800ba7d7c93e7781a9a7?pvs=21) 

[1.2 Why Docker is Important (Real-Life Example)](https://www.notion.so/1-2-Why-Docker-is-Important-Real-Life-Example-2e980fbdd36d807d9069fe84ebb1e770?pvs=21) 

[2. What is a Container?](https://www.notion.so/2-What-is-a-Container-2e980fbdd36d80d9b898f3f5af577465?pvs=21) 

[3. What is a Docker Registry? ](https://www.notion.so/3-What-is-a-Docker-Registry-2e980fbdd36d8066bad4d96395603d58?pvs=21) 

[3.1 Why Docker Registry is Needed](https://www.notion.so/3-1-Why-Docker-Registry-is-Needed-2e980fbdd36d800c8987f59a3648ba33?pvs=21) 

[3.2 Types of Docker Registries](https://www.notion.so/3-2-Types-of-Docker-Registries-2e980fbdd36d8092ba92d8a30eb2b020?pvs=21) 

[4. Dockerfile](https://www.notion.so/4-Dockerfile-2ef80fbdd36d80358823e59fefc3a953?pvs=21) 

[Basic Structure of a Dockerfile](https://www.notion.so/Basic-Structure-of-a-Dockerfile-2e980fbdd36d8077b3eed7c961717fcf?pvs=21) 

## 1. Introduction to Docker

### 1.1 What is a Docker?

- Docker is a platform that helps developers build, package, and run applications easily by using containers.
- Think of Docker as a way to bundle your app + everything it needs (code, libraries, dependencies, settings) into one unit, so it runs the same everywhere—on your laptop, a server, or the cloud.

### 1.2 Why Docker is Important (Real-Life Example)

**Without Docker:**

- Your PC → Python 3.11
- Server → Python 3.9
- Library versions mismatch
- App crashes

**With Docker:**

- Same environment on:
    - Laptop
    - VPS
    - AWS EC2

✅ **No environment conflict**

| Docker | Virtual Machine |
| --- | --- |
| Lightweight | Heavy |
| Fast start | Slow start |
| Shares OS kernel | Full OS |
| Uses less RAM | Uses more RAM |

## 2. What is a Container?

A way to package an application with all the necessary dependencies and configuration. A container is a lightweight, isolated environment that runs an application.

Unlike virtual machines:

- Containers share the host OS
- Start faster
- Use less memory
- Are easier to deploy

## 3. What is a Docker Registry?

A Docker registry is a centralized storage and distribution system for Docker images, which are the read-only templates used to create Docker containers. It acts as a library for container images, allowing developers to store, manage, and share their containerized applications efficiently. 

### 3.1 Why Docker Registry is Needed

**Without registry:**

- Images stay only on your local machine ❌
- Can’t deploy easily to server
- Can’t share with team

**With registry:**

- Push image from laptop
- Pull image on VPS / AWS
- Same image everywhere ✅

### 3.2 Types of Docker Registries

**1️⃣ Docker Hub (Public & Private)**

- Official registry by Docker
- Default registry

**2️⃣ Private Registry**

Used by companies for:

- Security
- Internal images

Examples:

- Self-hosted Docker Registry
- Harbor

**3️⃣ Cloud Registries (Very Important)**

| Platform | Registry |
| --- | --- |
| AWS | Amazon ECR |
| Google Cloud | GCR |
| Azure | ACR |
| GitHub | GitHub Container Registry |

## 4. Dockerfile

### What is a Dockerfile?

A Dockerfile is a text file that contains step-by-step instructions telling Docker how to build an image.

### Why Dockerfile is Needed

**Without Dockerfile:**

- You must manually install Python
- Install dependencies
- Copy code
- Run server

**With Dockerfile:**

```bash
docker build .
docker run image_name
```

✅ Everything automated

✅ Same environment everywhere

### Basic Structure of a Dockerfile

```docker
FROM python:3.13-slim
WORKDIR /meow_fact_app

COPY ./requirements.txt .
RUN pip install -r requirements.txt

COPY ./api_demo.py .
CMD ["python", "api_demo.py"]
```

**1️⃣ `FROM python:3.13-slim`**

```docker
FROM python:3.13-slim
```

- Chooses the **base image**

📌 Every Dockerfile must start with `FROM`.

**2️⃣ `WORKDIR /meow_fact_app`**

```docker
WORKDIR /meow_fact_app
```

- Sets the **working directory inside the container**
- All future commands run from this directory
- If it does not exist, Docker **creates it automatically**

Equivalent to:

```bash
cd /meow_fact_app
```

**3️⃣ `COPY ./requirements.txt .`**

```docker
COPY ./requirements.txt .
```

- Copies `requirements.txt`
- From your host machine
- Into the container’s current working directory (`/meow_fact_app`)

📌 The `.` means current working directory inside the container.

**4️⃣ `RUN pip install -r requirements.txt`**

```docker
RUN pip install -r requirements.txt
```

- Executes this command at build time
- Installs all Python dependencies listed in `requirements.txt`
- Creates a new image layer

**5️⃣ `COPY ./api_demo.py .`**

```docker
COPY ./api_demo.py .
```

- Copies the application file (`api_demo.py`)
- From host →to container
- Places it inside `/meow_fact_app`

📌 You can copy multiple files or entire folders, but here only one file is copied.

**Copy multiple files**

```docker
COPY file1.py file2.py .
```

**Copy a folder**

```docker
COPY ./src .
```

This would copy **everything inside `src/`** into the container.

**6️⃣ `CMD ["python", "api_demo.py"]`**

```docker
CMD ["python", "api_demo.py"]
```

- Defines the **default command** to run when the container starts
- Runs:
    
    ```bash
    python api_demo.py
    ```
    

### Benefits of `--no-cache-dir` with pip

`pip` **downloads packages** and stores them in a **cache directory** inside the system.

- `-no-cache-dir` tells pip:

> ❌ “Do NOT keep downloaded package files after installation”
> 

**Without `-no-cache-dir`**

- When we install the packages using pip without `-no-cache-dir`. Pip downloads packages and installs them. After that pip  keeps `.whl` and `.tar.gz` files in cache
    
    ```docker
    RUN pip install -r requirements.txt
    RUN pip install django
    ```
    
     Inside container:
    
    ```
    /root/.cache/pip/
    ├── requests-2.32.0.whl
    ├── flask-3.0.0.whl
    └──...
    ```
    
    **❌ Problems**
    
    - Larger Docker image
    - Useless files stay forever
    - Slower image pull & push
    - Wastes disk space on server

**With `-no-cache-dir`** 

When we install packages using pip with `-no-cache-dir`. After download and installs packages pip delete temp files immediately.

```docker
RUN pip install --no-cache-dir -r requirements.txt
RUN pip install --no-cache-di django
```

Inside container:

```
(no pipcache stored)
```

**✅ Benefits**

✔ Smaller image size

✔ Faster deployment

✔ Faster container start

✔ Cleaner & secure image

✔ Best practice for production

## Managing Docker Image

---

### Build New Image from Dockerfile on Current Directory

```
docker build -t django_docker_image .
```

- `docker build` → builds image
- `t django_docker_image` → docker image name
- `.` → current folder as build context

### Verify image was created

```
docker images
```

### To create another name (tag) for the SAME Docker image

```
 docker tag existing_docker_image new_image_name
```

### If Update Project

If we update project then build the same docker image using previous name

```
docker build -t django_docker_image .
```

### Remove Docker Image

```
docker rmi image_name
```

## Managing Docker Container

---

### Run Container

```
docker run -p 8000:8000 image_name/image_id
```

### Run Container Background(Optional)

```
docker run  -d -p 8000:8000 image_name/image_id
```

`-d` → run detached

### Run container background remove after stop

```
docker run  -d --rm -p 8000:8000 image_name/image_id
```

`--rm` → container is auto-removed

### Run container with Interactive Terminal

```
docker run  -it --rm image_name
```

`--it` → Interactive Terminal

### Set container name when run

```
docker run  -d --rm --name "mynew_container" -p 8000:8000 image_name/image_id
```

### Stop Container

```
docker stop container_name
```

### Remove Container

```
docker rm container_name
```

### Shows only running containers

```
docker ps
```

### **Shows all containers**, including stopped/exited ones

```
docker ps -a
```

## Work with Pre-Define Docker Image

### Pull Nginx

```
docker pull nginx
```

### Run Nginx

```
docker run  -d --rm -p 8080:80 nginx
```

## Docker Container with Interactive Mode

### Pull Nginx

```
docker pull nginx
```

## Push Docker Image on DockerHub

- Create a repository on the DockerHub
- Based on the repository name create a docker image on the local system.
- Then run this command to push image

```
docker pull nginx
```

## Docker Volume

---

### What is a Docker Volume?

Docker volumes are the preferred mechanism for persisting data generated by and used by Docker containers, ensuring data is not lost when a container is stopped, removed, or rebuilt.

### Problem without volumes

By default, container data is **temporary**.

- Container stops
- Container removed
- **All data is lost**

### Solution: Docker Volume

- With docker volume if we removed container data will be remains. Also new container can reuse previous data

### Why Docker Volumes are used

- Persistent data
- Database storage
- File uploads
- Logs
- Sharing data between containers

### Types of Docker Storage

| Type | Description | Use case |
| --- | --- | --- |
| **Volume**  | Managed by Docker | Best practice |
| Bind Mount | Maps host folder | Development |
| tmpfs | In-memory | Secrets / cache |

### Run container with docker volume

```
docker run -v volume_name:/docker_workdirectory/ docker_image
```

`-v` → volume

Example

```
docker run -v mydata:/python_app/ python_image
```

### Check Docker Volume List

```
docker volume ls
```

## **Docker bind mount**

A Docker bind mount is a method for sharing a file or directory from the host machine's filesystem directly into a container, making it accessible in real-time.

**Syntax**

```bash
docker run -v /host_path:/container_path image_name
```

Example

```bash
docker run -v C:/Users/SHAKIL/OneDrive/Desktop/test_project/bind_mount_demo/servers.txt:/bind_mount_app/servers.txt --rm bind_mount_app
```

## Connect Docker Container with Local Database

By default, Docker containers have their own network namespace. Our host machine (Windows) is not automatically visible inside the container as `localhost`.
So if our DB is running on our host (`localhost:3306` for MySQL or `localhost:5432` for PostgreSQL), the container cannot access it using `localhost`.

### Access host from Docker container

Docker provides a special hostname: `host.docker.internal` → resolves to our host machine IP from inside a container.

### Example: Django `settings.py`

If using **PostgreSQL** locally:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'mydb',
        'USER': 'postgres',
        'PASSWORD': 'mypassword',
        'HOST': 'host.docker.internal',  # important!
        'PORT': '5432',
    }
}
```

If using **MySQL** locally:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'mydb',
        'USER': 'root',
        'PASSWORD': 'mypassword',
        'HOST': 'host.docker.internal',
        'PORT': '3306',
    }
}
```

## MySQL in Docker

### Step 1️⃣ Pull MySQL Image

```bash
docker pull mysql:oraclelinux9
```

---

### Step 2️⃣ Run MySQL Container

```bash
docker run -d -e MYSQL_ROOT_PASSWORD="root" -e MYSQL_DATABASE="userinfo" --name mysql_db mysql:oraclelinux9
```

```bash
docker run -d --env MYSQL_ROOT_PASSWORD="root" --env MYSQL_DATABASE="userinfo" --name mysql_db mysql:oraclelinux9
```

`Note:` Here `-e` and `--env` both method are same

### 🔍 Explanation

| Option | Meaning |
| --- | --- |
| `-d` | Run in background |
| `--name mysql_db` | Container name |
| `MYSQL_ROOT_PASSWORD` | Root password |
| `MYSQL_DATABASE` | Auto-create database |
| `MYSQL_USER` | Create user |
| `MYSQL_PASSWORD` | User password |
| `-p 3306:3306` | Expose MySQL port |
| `mysql:oraclelinux9` | Mysql Image name |

---

### Step 3️⃣ Check MySQL is Running

```bash
docker ps
```

### Step 4️⃣ Login to MySQL Container

```bash
docker exec -it mysql_db mysql -u root -p
```

Enter password like → `root123`

## Docker Network

## What is a Docker Network?

Docker networking is a system that allows Docker containers to communicate with each other, the host machine, and the outside world. It provides a flexible and isolated environment for applications by abstracting the underlying network infrastructure. Docker uses various network drivers to facilitate different communication requirements, from single-host isolation to multi-host distributed systems. 

**Think of it like:**

> A private LAN for containers
> 

## Network Drivers

Docker provides several built-in network drivers, each suited for different use cases:

- **Bridge** - The default network driver. When you run a container without specifying a network, it connects to the default bridge network. Containers on the same bridge network can communicate with each other.
    - Containers can communicate to each other
    - Container and Host can communicate via bridge
    - Containers can only communicate by IP address, not by container name.
- **Host -** Removes network isolation between the container and the Docker host, using the host's networking directly. The container shares the host's network stack, which can provide better performance but less isolation.
- **Overlay** - Creates a distributed network across multiple Docker hosts, typically used in Docker Swarm mode. Enables containers on different hosts to communicate securely.
- **Macvlan** - Assigns a MAC address to a container, making it appear as a physical device on your network. Useful when you need containers to look like physical hosts on the network.
- **None** - Disables all networking for a container. The container is completely isolated.
- **IPvlan** - Similar to Macvlan but gives users more control over IPv4 and IPv6 addressing.

### Common Commands

```bash
# List networks
docker network ls

# Create a custom network
docker network create my-network

# Inspect a network
docker network inspect bridge

# Connect a running container to a network
docker network connect my-network my-container

# Disconnect a container from a network
docker network disconnect my-network my-container

# Remove a network
docker network rm my-network

# Run a container on a specific network
docker run --network=my-network nginx
```

### Now we run the MySQL and Python application in same network

Run the MySql with the User-defined Docker network:

```bash
docker run -d -e MYSQL_ROOT_PASSWORD="root" -e MYSQL_DATABASE="userinfo" --name mysql_db --network my-net my
sql:oraclelinux9
```

Run the Python with the User-defined Docker network:

```bash
docker run --rm --network my-net docker_mysql_app
```

After create docker network. mysql configuration is:

```bash
connection = pymysql.connect(
        host="mysql_container",
        user="root",
        password="root",
        database='userinfo'
    )
```

## Docker Compose

Docker Compose is a tool for defining and running multi-container Docker applications. It uses a single YAML file (typically named `compose.yaml`) to configure all the application's services, networks, and volumes, which can then be managed with a single command. 

### Why Do We Need Docker Compose?

**Without Docker Compose:**

```bash
docker run -d --name web -p 8000:8000 django_app
docker run -d --name db -e MYSQL_ROOT_PASSWORD=123 mysql
docker run -d --name redis redis
```

❌ Hard to manage

❌ Error-prone

❌ Not scalable

**With Docker Compose:**

```bash
docker compose up
```

✅ Simple

✅ Clean

✅ Production-ready

### **How It Works**

1. **Define the environment**: A Dockerfile is used to define how to build individual container images.
2. **Define services**: A `compose.yaml` file specifies the services that make up the application (e.g., `web`, `database`), which images they use (or which Dockerfile to build from), port mappings, volumes for data persistence, and network configurations.
3. **Run the application**: A single command, `docker compose up`, builds (if necessary) and starts all the defined services, networks, and volumes.

### Example-1: Run Docker-Compose using Single MySQL Container

```yaml
services:
  mysqldb:
    image: 'mysql:oraclelinux9'
    container_name: mysql_db
    environment:
      - MYSQL_ROOT_PASSWORD="root"
      - MYSQL_DATABASE="userinfo"
```

Then run: `docker-compose up`

Run Compose in Detach Mode:

```bash
docker compose up -d
```

### Example-2: Run Docker-Compose with MySQL and Python Interactive Mode

```yaml
services:
  mysqldb:
    image: 'mysql:oraclelinux9'
    container_name: mysql_db
    environment:
      - MYSQL_ROOT_PASSWORD=root
      - MYSQL_DATABASE=userinfo
    healthcheck:
      test: ["CMD", "mysqladmin","ping","-h","localhost"]
      timeout: 20s
      retries: 10

  python_app:
    build: ./
    container_name: docker_mysql_app
    depends_on:
      mysqldb:
        condition: service_healthy
    stdin_open: true
    tty: true
```

`Note:` After run this command our compose run perfectly but problem is interactive mode not working.  For this reason we can run our service individually mention by `service_name`

```bash
# First run mysql service
docker-compose run -d mysqldb

# Then run python service
docker-compose run python_app
```

`Important Note:` On the python_app we mention `depends_on: mysqldb` That’s means if i run second service it run the first service automatically.

```bash
docker-compose run --rm python_app
```

### Docker-Compose with Volume

```yaml
services:
  mysqldb:
    image: 'mysql:oraclelinux9'
    container_name: mysql_db
    environment:
      - MYSQL_ROOT_PASSWORD=root
      - MYSQL_DATABASE=userinfo
    volumes: # ----Docker volume
      - mysql_data:/var/lib/mysql

    healthcheck:
      test: ["CMD", "mysqladmin","ping","-h","localhost"]
      timeout: 20s
      retries: 10

  python_app:
    build: ./
    container_name: docker_mysql_app
    depends_on:
      mysqldb:
        condition: service_healthy
    stdin_open: true
    tty: true

volumes: # ----Docker volume
  mysql_data:
```

### Docker-Compose with Ports

```yaml
services:
  djangoweb:
    build: ./
    container_name: django_compose_app
    ports:
      - 8000:8000
```