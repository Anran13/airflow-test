要在 Docker Desktop 中使用這個 `apache/airflow:slim-latest-python3.13` 映像檔（Image）來建立並執行容器（Container），最直接、最不容易出錯的方式是透過 **終端機（Terminal）指令** 來拉取並運行它。

以下是完整的安裝與啟動步驟：

---

### 步驟 1：確保 Docker Desktop 已啟動

請先打開你電腦上的 **Docker Desktop** 應用程式，確認左下角的狀態條顯示為綠色的 **"Engine Running"**。

### 步驟 2：打開你的終端機

根據你的作業系統，打開對應的終端機：

* **Windows:** 可以使用 PowerShell 或 Command Prompt (CMD)。
* **Mac / Linux:** 打開 Terminal。

### 步驟 3：拉取（Pull）該映像檔

在終端機中輸入以下指令，將 Docker Hub 上的這個特定版本 Image 下載到你的本機電腦：

```bash
docker pull apache/airflow:slim-latest-python3.13

```

*執行後，你會在 Docker Desktop 的 **Images** 分頁中看到這條紀錄。*

### 步驟 4：建立並執行容器 (Run Container)

Airflow 在啟動時通常需要初始化資料庫，並且需要設定 `AIRFLOW_UID`（在 Linux/Mac 上防範權限問題）。

請在終端機執行以下指令來啟動一個測試用的 Airflow 容器：

#### Windows (PowerShell) 執行：

```powershell
docker run -d `
  --name my_airflow_test `
  -p 8080:8080 `
  -e AIRFLOW__CORE__LOAD_EXAMPLES=True `
  apache/airflow:slim-latest-python3.13 `
  standalone

```

#### Mac / Linux (或 Git Bash) 執行：

```bash
docker run -d \
  --name my_airflow_test \
  -p 8080:8080 \
  -e AIRFLOW__CORE__LOAD_EXAMPLES=True \
  --user "$(id -u):0" \
  apache/airflow:slim-latest-python3.13 \
  standalone

```

> **指令參數小解密：**
> * `-d`: 在背景模式（Detached mode）執行容器。
> * `--name my_airflow_test`: 將這個容器命名為 `my_airflow_test`。
> * `-p 8080:8080`: 將容器內的 8080 連接埠對應到你實體電腦的 8080 連接埠。
> * `standalone`: 這是 Airflow 2.x 提供的便捷指令，它會自動幫你初始化資料庫、建立預設管理員帳號，並同時啟動 Webserver 和 Scheduler。
> 
> 

---

### 步驟 5：登入 Airflow Web UI

1. 容器啟動約 10~20 秒後，打開瀏覽器輸入：`http://localhost:8080`
2. **尋找登入密碼：**
* 回到 **Docker Desktop**，點擊 **Containers** 分頁。
* 點進你剛剛建立的 `my_airflow_test` 容器。
* 查看 **Logs**（日誌），往上捲動會看到一組自動產生的密碼，格式類似：
> `Login with username: admin  password: xxxxxxxx`




3. 使用帳號 `admin` 與日誌中的密碼即可成功登入 Airflow 控制台！

### ⚠️ 溫馨提醒（關於 slim 版本）

你選擇的 `slim` 版本是**極簡版**，它為了縮減檔案大小（約 264MB），並沒有預先安裝其他的 Provider 套件（例如 Amazon, Google, PostgreSQL 等連線套件）。

如果你後續開發發現需要連接其他外部資料庫或雲端服務，會需要透過自訂 `Dockerfile` 或是進入容器內手動 `pip install` 補上需要的套件喔！