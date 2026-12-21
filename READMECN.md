# Product Manager — 多用户商品管理系统

一个基于 **Flask** 构建的多用户商品管理系统，采用 **应用工厂（Application Factory）+ 蓝图（Blueprint）** 分层架构，实现了用户注册登录、会话管理、商品增删改查（CRUD）以及基于资源归属的访问控制。

> 本地默认使用 **SQLite** 开箱即用，同时也支持通过环境变量 `DATABASE_URL` 切换为 PostgreSQL。

## 核心功能

* **用户认证与会话管理**
  * 支持用户注册（含用户名/邮箱唯一性校验）与登录（支持 *Remember Me*）
  * 使用 `Werkzeug` 对密码进行哈希加密存储（`String(256)`），不保存明文密码
  * 基于 `Flask-Login` 实现路由保护（`@login_required`）与会话自动刷新/过期
  * 登录回跳对 `next` 参数进行校验，防止开放重定向（Open Redirect）漏洞
* **商品管理（CRUD）**
  * 支持商品列表浏览、新增（自动绑定当前登录用户的 `user_id`）、编辑与删除
  * 使用 `Flask-WTF` / `WTForms` 实现表单字段类型转换、数据校验与 CSRF 防护
  * `Product.productname` 与表单字段统一命名，支持编辑页自动回填
* **资源归属控制**
  * 编辑与删除操作强制校验资源归属权，仅商品创建者本人可修改或删除自己的商品

## 技术栈

* **后端框架**：Flask, Blueprint
* **数据库与 ORM**：SQLite（默认）/ PostgreSQL（可选）, Flask-SQLAlchemy
* **认证与安全**：Flask-Login, Flask-WTF / WTForms, Werkzeug Security
* **前端模板**：Jinja2 + HTML (`templates/`)

## 项目结构

```text
ProductManager/
├── app/
│   ├── __init__.py      # 应用工厂 create_app()，初始化扩展、注册蓝图、自动建表
│   ├── extensions.py    # 集中管理 db 与 login_manager 实例，避免循环导入
│   ├── models.py        # User 与 Product 数据模型及 user_loader
│   ├── forms.py         # 登录、注册、商品表单及自定义查重校验器
│   ├── route.py         # main 蓝图路由与核心业务逻辑
│   └── templates/       # Jinja2 HTML 模板
├── config.py            # 环境配置（SECRET_KEY、数据库 URI、Session 策略）
├── run.py               # 本地启动入口
├── requirements.txt     # 项目依赖
└── README.md
```

## 快速启动（本地开发）

### 1. 克隆仓库并创建虚拟环境

```bash
git clone https://github.com/BryantChen0/ProductManagerPrivate.git
cd ProductManager

python -m venv venv
```

激活虚拟环境：

* **Windows (PowerShell)**:
  ```powershell
  .\venv\Scripts\Activate.ps1
  ```
* **macOS / Linux**:
  ```bash
  source venv/bin/activate
  ```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

> **提示**：本地默认使用 SQLite，无需安装 PostgreSQL 或 `psycopg2-binary`。如果旧版 `requirements.txt` 中包含生产环境依赖，可在安装前移除 `psycopg2-binary` 和 `gunicorn`。

### 3. 配置环境变量（可选）

项目内置了本地默认配置，不设置环境变量也可直接运行。如需自定义密钥或切换数据库，可设置：

```bash
# macOS / Linux
export SECRET_KEY="your-random-secret-key"
export DATABASE_URL="sqlite:///products.db"
export PORT=5000

# Windows (PowerShell)
$env:SECRET_KEY="your-random-secret-key"
$env:DATABASE_URL="sqlite:///products.db"
$env:PORT="5000"
```

### 4. 启动服务

```bash
python run.py
```

打开浏览器访问：`http://127.0.0.1:5000`

首次启动时，应用会自动在上下文中执行 `db.create_all()` 创建数据表。

## 主要路由

| 路由 | 方法 | 需要登录 | 说明 |
| :--- | :--- | :--- | :--- |
| `/` | GET | 否 | 首页 |
| `/register` | GET, POST | 否 | 用户注册（含查重校验） |
| `/login` | GET, POST | 否 | 用户登录 |
| `/logout` | GET | 否 | 退出登录 |
| `/products` | GET | 是 | 查看商品列表 |
| `/add_products` | GET, POST | 是 | 新增商品 |
| `/edit_product/<id>` | GET, POST | 是 | 编辑商品（仅创建者） |
| `/delete_product/<id>` | GET | 是 | 删除商品（仅创建者） |
