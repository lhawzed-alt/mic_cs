from config import config_manager


def check_models_exist():
    target_models = ["gemini-3.1-flash-lite", "deepseek-4.1-flash"]
    all_models = config_manager.get_all_models()
    
    print("=== 模型存在性检查 ===\n")
    print(f"配置的模型列表:")
    for config_id, models in all_models.items():
        print(f"  ID {config_id}: {models}")
    print()
    
    for model in target_models:
        found = False
        found_in = []
        for config_id, models in all_models.items():
            if model in models:
                found = True
                found_in.append(config_id)
        
        if found:
            print(f"[OK] {model}: True (存在于 ID: {', '.join(found_in)})")
        else:
            print(f"[NO] {model}: False (不存在于任何配置中)")
    
    print("\n=== 检查完成 ===")


if __name__ == "__main__":
    check_models_exist()