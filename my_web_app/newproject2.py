import os

def create_project_structure():
    # تعریف ساختار پوشه‌ها و فایل‌ها
    structure = {
        "my_web_app": {
            "main.py": "",
            "views": {
                "__init__.py": "",
                "home.py": "",
                "catalog.py": "", 
                "profile.py": "",
                "cart.py": "",
                "wallet.py":"",
                "admin.py": "",
                "support.py": "",
                "search.py": "",
            },
            "models": {
                "__init__.py": "",
                "user.py": "",
                "product.py": "",
                "order.py": ""
            },
            "utils": {
                "__init__.py": "",
                "database.py": ""
            },
            "assets": {
                "fonts": {
                    # این پوشه خالی می‌ماند برای فونت‌ها
                }
            }
        }
    }
    
    def create_files(base_path, structure):
        for name, content in structure.items():
            path = os.path.join(base_path, name)
            
            if isinstance(content, dict):
                # اگر دیکشنری است، یعنی یک پوشه است
                os.makedirs(path, exist_ok=True)
                create_files(path, content)
            else:
                # اگر استرینگ است، یعنی یک فایل است
                with open(path, 'w', encoding='utf-8') as f:
                    f.write(content)
    
     # ایجاد ساختار
    base_dir = os.getcwd()
    create_files(base_dir, structure)
    print("✅ ساختار پروژه با موفقیت ایجاد شد!")

if __name__ == "__main__":
    create_project_structure()