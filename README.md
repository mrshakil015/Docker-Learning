# Docker-Learning

## What is a Docker?

**Docker** is a platform that helps developers **build, package, and run applications** easily by using **containers**.
Think of Docker as a way to **bundle your app + everything it needs** (code, libraries, dependencies, settings) into one unit, so it runs **the same everywhere**—on your laptop, a server, or the cloud.

## Why Docker is Important (Real-Life Example)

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

## What is a Container?

A way to package an application with all the necessary dependencies and configuration. A **container** is a lightweight, isolated environment that runs an application.

Unlike virtual machines:

- Containers **share the host OS**
- Start **faster**
- Use **less memory**
- Are easier to deploy

## Flow of Docker

```
Dockerfile
   ↓ docker build
Docker Image
   ↓ docker run
Container
```

## What is a Dockerfile?

---

A **Dockerfile** is a **text file** that contains **step-by-step instructions** telling Docker **how to build an image**.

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

## What is a Docker Registry?

---

A **Docker Registry** is a **place to store and share Docker images**.

### Why Docker Registry is Needed

**Without registry:**

- Images stay only on your local machine ❌
- Can’t deploy easily to server
- Can’t share with team

**With registry:**

- Push image from laptop
- Pull image on VPS / AWS
- Same image everywhere ✅

### Types of Docker Registries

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

## Now Run Docker

### Basic Structure of a Dockerfile

```docker
FROM python:3.13-slim
WORKDIR /meow_fact_app

COPY ./requirements.txt .
RUN pip install -r requirements.txt

COPY ./api_demo.py .
CMD ["python", "api_demo.py"]
```

### 1️⃣ `FROM python:3.13-slim`

```docker
FROM python:3.13-slim
```

- Chooses the **base image**

📌 Every Dockerfile must start with `FROM`.

### 2️⃣ `WORKDIR /meow_fact_app`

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

### 3️⃣ `COPY ./requirements.txt .`

```docker
COPY ./requirements.txt .
```

- Copies `requirements.txt`
- From your host machine
- Into the container’s current working directory (`/meow_fact_app`)

📌 The `.` means current working directory inside the container.

### 4️⃣ `RUN pip install -r requirements.txt`

```docker
RUN pip install -r requirements.txt
```

- Executes this command at build time
- Installs all Python dependencies listed in `requirements.txt`
- Creates a new image layer

### 5️⃣ `COPY ./api_demo.py .`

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

### 6️⃣ `CMD ["python", "api_demo.py"]`

```docker
CMD ["python", "api_demo.py"]
```

- Defines the **default command** to run when the container starts
- Runs:
    
    ```bash
    python api_demo.py
    ```
    

## Benefits of `--no-cache-dir` with pip

---

`pip` **downloads packages** and stores them in a **cache directory** inside the system.

- `-no-cache-dir` tells pip:

> ❌ “Do NOT keep downloaded package files after installation”
> 

### Without `-no-cache-dir`

When we install the packages using pip without `-no-cache-dir`. Pip downloads packages and installs them. After that pip  keeps `.whl` and `.tar.gz` files in cache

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

### ❌ Problems

- Larger Docker image
- Useless files stay forever
- Slower image pull & push
- Wastes disk space on server

### With `-no-cache-dir`

When we install packages using pip with `-no-cache-dir`. After download and installs packages pip delete temp files immediately.

```docker
RUN pip install --no-cache-dir -r requirements.txt
RUN pip install --no-cache-di django
```

Inside container:

```
(no pipcache stored)
```

### ✅ Benefits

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
docker run -d \
  --name mysql_db \
  -e MYSQL_ROOT_PASSWORD="root123" \
  -e MYSQL_DATABASE="testdb" \
  -e MYSQL_USER="testuser" \
  -e MYSQL_PASSWORD="test123" \
  -p 3306:3306 \
  mysql:oraclelinux9
```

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

##