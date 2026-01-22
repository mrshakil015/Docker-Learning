## Context
## 1. Introduction to Docker
- [1. Introduction to Docker](./01-introduction/README.md)
- [1.1 What is Docker?](./01-introduction/what-is-docker.md)
- [1.2 Why Docker is Important (Real-Life Example)](./01-introduction/why-docker-important.md)

## 2. Docker Installation Process on Linux
- [2. Docker Installation Process on Linux](./02-installation/docker-install-linux.md)

## 3. Docker Registry
- [3. What is a Docker Registry?](./03-docker-registry/README.md)
- [3.1 Why Docker Registry is Needed](./03-docker-registry/why-registry.md)
- [3.2 Types of Docker Registries](./03-docker-registry/types-of-registries.md)

## 4. Dockerfile
- [4. Dockerfile](./04-dockerfile/README.md)
- [4.1 What is a Dockerfile?](./04-dockerfile/README.md#what-is-a-dockerfile)
- [4.2 Why Dockerfile is Needed](./04-dockerfile/README.md#why-dockerfile-is-needed)
- [4.3 Basic Structure of a Dockerfile](./04-dockerfile/structure.md)
- [4.4 Benefits of `--no-cache-dir` with pip](./04-dockerfile/no-cache-pip.md)

## 5. Managing Docker Image
- [5. Managing Docker Image](./05-docker-image/README.md)
- [5.1 What is Docker Image?](./05-docker-image/what-is-image.md)
- [5.2 Necessary Commands of Docker Images](./05-docker-image/image-commands.md)
- [5.3 Work with Predefined Docker Image](./05-docker-image/predefined-image.md)

## 6. Managing Docker Container
- [6. Managing Docker Container](./06-docker-container/README.md)
- [6.1 What is a Container?](./06-docker-container/what-is-container.md)
- [6.2 Necessary Commands of Docker Container](./06-docker-container/container-commands.md)

## 7. Docker Volume
- [7. Docker Volume](./07-docker-volume/README.md)
- [7.1 What is a Docker Volume?](./07-docker-volume/what-is-volume.md)
- [7.2 Why Docker Volumes are Used](./07-docker-volume/why-volume.md)
- [7.3 Types of Docker Storage](./07-docker-volume/storage-types.md)
- [7.4 Docker Bind Mount](./07-docker-volume/bind-mount.md)

## 8. Connect Docker Container with Local Database
- [8. Connect Docker Container with Local Database](./08-connect-local-db/README.md)

## 9. MySQL in Docker
- [9. MySQL in Docker](./09-mysql-docker/README.md)

## 10. Docker Network
- [10. Docker Network](./10-docker-network/README.md)
- [10.1 What is a Docker Network?](./10-docker-network/what-is-network.md)
- [10.2 Types of Network Drivers](./10-docker-network/network-drivers.md)
- [10.3 Necessary Commands of Docker Network](./10-docker-network/network-commands.md)
- [10.4 Run MySQL and Python Application in Same Network](./10-docker-network/mysql-python-network.md)

## 11. Docker Compose
- [11. Docker Compose](./11-docker-compose/README.md)
- [11.1 What is Docker Compose?](./11-docker-compose/what-is-compose.md)
- [11.2 Why Do We Need Docker Compose?](./11-docker-compose/why-compose.md)
- [11.3 How It Works](./11-docker-compose/how-it-works.md)
- [11.4 Example: Single MySQL Container](./11-docker-compose/example-mysql.md)
- [11.5 Example: MySQL + Python Interactive Mode](./11-docker-compose/example-mysql-python.md)
- [11.6 Docker Compose with Volume](./11-docker-compose/compose-volume.md)
- [11.7 Docker Compose with Ports](./11-docker-compose/compose-ports.md)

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

## 2. Docker Installation Process on Linux

**Run the following command to uninstall all conflicting packages:**

```bash
sudo apt remove $(dpkg --get-selections docker.io docker-compose docker-compose-v2 docker-doc podman-docker containerd runc | cut -f1)
```

**Before installing Docker:**

```bash
sudo apt update
sudo apt install ca-certificates curl
```

✔ Updates package list

✔ Installs required system tools

**Add Docker’s Official GPG Key**

```bash
sudo install -m 0755 -d /etc/apt/keyrings
sudo curl -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc
sudo chmod a+r /etc/apt/keyrings/docker.asc
```

✔ Verifies Docker packages

✔ Ensures security

**Add Docker Repository**

```bash
sudo tee /etc/apt/sources.list.d/docker.sources <<EOF
Types: deb
URIs: https://download.docker.com/linux/ubuntu
Suites: $(. /etc/os-release && echo "${UBUNTU_CODENAME:-$VERSION_CODENAME}")
Components: stable
Signed-By: /etc/apt/keyrings/docker.asc
EOF
```

✔ Adds Docker’s official repository

✔ Enables latest stable Docker versions

**Install Docker Engine**

```bash
sudo apt update
sudo apt install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
```

✔ Installs:

- Docker Engine
- Docker CLI
- Container runtime
- Docker Compose (v2)

**Verify Docker Installation**

```bash
docker --version
docker compose version
```

The Docker service starts automatically after installation. To verify that Docker is running, use:

```bash
sudo systemctl status docker
```

If docker is enable run the below command:

```bash
sudo systemctl start docker
```

Verify that the installation is successful by running the `hello-world` image:

```bash
sudo docker run hello-world
```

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

### 4.1 What is a Dockerfile?

A Dockerfile is a plain text document that contains a series of instructions the Docker engine reads to automatically build a Docker image. It serves as a blueprint or recipe that defines exactly how to construct the containerized environment, from the base operating system to the application dependencies and startup commands. 

### 4.2 Why Dockerfile is Needed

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

### 4.3 Basic Structure of a Dockerfile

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
    

### 4.4 Benefits of `--no-cache-dir` with pip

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

## 5. Managing Docker Image

### 5.1 What is Docker Image?

A Docker image is a read-only template that contains everything needed to run an application:

- Application code
- Dependencies/libraries
- Runtime environment
- System tools
- Configuration files
- Environment variables

### 5.2 Necessary command of Docker Images

**Build New Image from Dockerfile on Current Directory**

```
docker build -t django_docker_image .
```

- `docker build` → builds image
- `t django_docker_image` → docker image name
- `.` → current folder as build context

**Verify image was created**

```
docker images
```

**To create another name (tag) for the same Docker image**

```
 docker tag existing_docker_image new_image_name
```

**If update project**

- If we update project then build the same docker image using previous name

```
docker build -t django_docker_image .
```

**Remove Docker Image**

```
docker rmi image_name
```

### 5.3 Work with Pre-Define Docker Image

**Pull Nginx**

```
docker pull nginx
```

**Run Nginx**

```
docker run  -d --rm -p 8080:80 nginx
```

## 6. Managing Docker Container

### 6.1 What is a Container?

A way to package an application with all the necessary dependencies and configuration. A container is a lightweight, isolated environment that runs an application.

Unlike virtual machines:

- Containers share the host OS
- Start faster
- Use less memory
- Are easier to deploy

### 6.2 Necessary Command of Docker Container

**Run Container**

```
docker run -p 8000:8000 image_name/image_id
```

**Run Container Background(Optional)**

```
docker run  -d -p 8000:8000 image_name/image_id
```

- `-d` → run detached

**Run container background remove after stop**

```
docker run  -d --rm -p 8000:8000 image_name/image_id
```

- `--rm` → container is auto-removed

**Run container with Interactive Terminal**

```
docker run  -it --rm image_name
```

- `--it` → Interactive Terminal

**Set container name when run**

```
docker run  -d --rm --name "mynew_container" -p 8000:8000 image_name/image_id
```

**Stop Container**

```
docker stop container_name
```

**Remove Container**

```
docker rm container_name
```

**Shows only running containers**

```
docker ps
```

**Shows all containers, including stopped/exited ones**

```
docker ps -a
```

## 7. Docker Volume

### 7.1 What is a Docker Volume?

Docker volumes are the preferred mechanism for persisting data generated by and used by Docker containers, ensuring data is not lost when a container is stopped, removed, or rebuilt.

**Problem without volumes**

By default, container data is **temporary**.

- Container stops
- Container removed
- **All data is lost**

**Solution: Docker Volume**

- With docker volume if we removed container data will be remains. Also new container can reuse previous data

### 7.2 Why Docker Volumes are used

- Persistent data
- Database storage
- File uploads
- Logs
- Sharing data between containers

### 7.3 Types of Docker Storage

| Type | Description | Use case |
| --- | --- | --- |
| **Volume**  | Managed by Docker | Best practice |
| Bind Mount | Maps host folder | Development |
| tmpfs | In-memory | Secrets / cache |

### Run container with docker volume

```
docker run -v volume_name:/docker_workdirectory/ docker_image
```

- `-v` → volume

Example

```
docker run -v mydata:/python_app/ python_image
```

### Check Docker Volume List

```
docker volume ls
```

### **7.4 Docker Bind Mount**

A Docker bind mount is a method for sharing a file or directory from the host machine's filesystem directly into a container, making it accessible in real-time.

**Syntax**

```bash
docker run -v /host_path:/container_path image_name
```

Example

```bash
docker run -v C:/Users/SHAKIL/OneDrive/Desktop/test_project/bind_mount_demo/servers.txt:/bind_mount_app/servers.txt --rm bind_mount_app
```

## 8. Connect Docker Container with Local Database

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

## 9. MySQL in Docker

### Step 1️⃣ Pull MySQL Image

```bash
docker pull mysql:oraclelinux9
```

### Step 2️⃣ Run MySQL Container

```bash
docker run -d -e MYSQL_ROOT_PASSWORD="root" -e MYSQL_DATABASE="userinfo" --name mysql_db mysql:oraclelinux9
```

```bash
docker run -d --env MYSQL_ROOT_PASSWORD="root" --env MYSQL_DATABASE="userinfo" --name mysql_db mysql:oraclelinux9
```

`Note:` Here `-e` and `--env` both method are same

**🔍 Explanation**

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

### Step 3️⃣ Check MySQL is Running

```bash
docker ps
```

### Step 4️⃣ Login to MySQL Container

```bash
docker exec -it mysql_db mysql -u root -p
```

Enter password like → `root123`

## 10. Docker Network

### 10.1 What is a Docker Network?

Docker networking is a system that allows Docker containers to communicate with each other, the host machine, and the outside world. It provides a flexible and isolated environment for applications by abstracting the underlying network infrastructure. Docker uses various network drivers to facilitate different communication requirements, from single-host isolation to multi-host distributed systems. 

**Think of it like:**

> A private LAN for containers
> 

### 10.2 Types of Network Drivers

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

### 10.3 Necessary Commands of Docker Network

**List networks**

```bash
docker network ls
```

**Create a custom network**

```bash
docker network create my-network
```

**Inspect a network**

```bash
docker network inspect bridge
```

**Connect a running container to a network**

```bash
docker network connect my-network my-container
```

**Disconnect a container from a network**

```bash
docker network disconnect my-network my-container
```

**Remove a network**

```bash
docker network rm my-network
```

**Run a container on a specific network**

```bash
docker run --network=my-network nginx
```

### 10.4 Run MySQL and Python application in same network

Run the Python with the User-defined Docker network:

```bash
docker run -d --rm --network my-net docker_mysql_app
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

## 11. Docker Compose

### 11.1 What is Docker Compose?

Docker Compose is a tool for defining and running multi-container Docker applications. It uses a single YAML file (typically named `compose.yaml`) to configure all the application's services, networks, and volumes, which can then be managed with a single command. 

### 11.2 Why Do We Need Docker Compose?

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

After configure the docker compose file just need to run this command.

```bash
docker compose up
```

✅ Simple

✅ Clean

✅ Production-ready

### **11.3 How It Works**

1. **Define the environment**: A Dockerfile is used to define how to build individual container images.
2. **Define services**: A `compose.yaml` file specifies the services that make up the application (e.g., `web`, `database`), which images they use (or which Dockerfile to build from), port mappings, volumes for data persistence, and network configurations.
3. **Run the application**: A single command, `docker compose up`, builds (if necessary) and starts all the defined services, networks, and volumes.

### 11.4 Example-1: Run Docker-Compose using Single MySQL Container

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

### 11.5 Example-2: Run Docker-Compose with MySQL and Python Interactive Mode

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

- `Note:` After run this command our compose run perfectly but problem is interactive mode not working.  For this reason we can run our service individually mention by `service_name`
    
    ```bash
    # First run mysql service
    docker-compose run -d mysqldb
    
    # Then run python service
    docker-compose run python_app
    ```
    
- `Important Note:` On the python_app we mention `depends_on: mysqldb` That’s means if i run second service it run the first service automatically.
    
    ```bash
    docker-compose run --rm python_app
    ```
    

### 11.6 Docker-Compose with Volume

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

### 11.7 Docker-Compose with Ports

```yaml
services:
  djangoweb:
    build: ./
    container_name: django_compose_app
    ports:
      - 8000:8000
```
