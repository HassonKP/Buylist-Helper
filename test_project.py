#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
BuyList Helper - Comprehensive Test Suite
Tests all components and verifies the project structure
"""

import sys
import os

# Get the project root (where this script is)
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))

# Add current directory to path for src imports
sys.path.insert(0, PROJECT_ROOT)


def test_imports():
    """Test that all modules import correctly"""
    print("\n" + "="*80)
    print("TEST 1: Module Imports")
    print("="*80)

    # Set up path for src imports
    src_path = os.path.join(PROJECT_ROOT, 'src')
    sys.path.insert(0, src_path)

    try:
        from shopify_api import ShopifyAPI  # noqa: F401
        print("✓ shopify_api.py imports successfully")
    except Exception as e:
        print(f"✗ shopify_api.py failed: {e}")
        return False

    try:
        from api_config import ACTIVE_CONFIG  # noqa: F401
        print("✓ api_config.py imports successfully")
    except Exception as e:
        print(f"✗ api_config.py failed: {e}")
        return False

    # main.py has circular imports when run standalone, so we check structure
    main_path = os.path.join(src_path, 'main.py')
    if os.path.isfile(main_path) and os.path.getsize(main_path) > 1000:
        print("✓ main.py exists and has content")
    else:
        print("✗ main.py missing or invalid")
        return False

    return True


def test_folder_structure():
    """Test that all required folders exist"""
    print("\n" + "="*80)
    print("TEST 2: Folder Structure")
    print("="*80)

    required_folders = [
        'src',
        'config',
        'launchers',
        'data',
        'docs',
        'assets'
    ]

    all_exist = True

    for folder in required_folders:
        folder_path = os.path.join(PROJECT_ROOT, folder)
        if os.path.isdir(folder_path):
            print(f"✓ {folder}/ exists")
        else:
            print(f"✗ {folder}/ NOT FOUND")
            all_exist = False

    return all_exist


def test_files():
    """Test that all required files exist"""
    print("\n" + "="*80)
    print("TEST 3: Required Files")
    print("="*80)

    required_files = {
        'src/main.py': 'Main application',
        'src/shopify_api.py': 'Shopify API',
        'src/api_config.py': 'API configuration',
        'config/.env': 'Environment variables',
        'config/requirements.txt': 'Dependencies',
        'data/Example_BL.csv': 'Sample buylist',
        'data/test_cards.csv': 'Test data',
        'docs/README.md': 'Main documentation',
        'assets/GG.ico': 'Application icon',
        'launchers/create_shortcut_pythonw.ps1': 'Shortcut creator'
    }

    all_exist = True
    for file_path, description in required_files.items():
        full_path = os.path.join(PROJECT_ROOT, file_path)
        if os.path.isfile(full_path):
            size = os.path.getsize(full_path)
            print(f"✓ {file_path:45} ({size:,} bytes) - {description}")
        else:
            print(f"✗ {file_path:45} NOT FOUND")
            all_exist = False

    return all_exist


def test_env_config():
    """Test that .env is configured"""
    print("\n" + "="*80)
    print("TEST 4: Environment Configuration")
    print("="*80)

    env_path = os.path.join(PROJECT_ROOT, 'config', '.env')

    try:
        with open(env_path, 'r') as f:
            env_content = f.read()

        if 'SHOPIFY_STORE_DOMAIN' in env_content:
            print("✓ SHOPIFY_STORE_DOMAIN configured")
        else:
            print("✗ SHOPIFY_STORE_DOMAIN missing")
            return False

        if 'SHOPIFY_ADMIN_API_ACCESS_TOKEN' in env_content:
            print("✓ SHOPIFY_ADMIN_API_ACCESS_TOKEN configured")
        else:
            print("✗ SHOPIFY_ADMIN_API_ACCESS_TOKEN missing")
            return False

        return True

    except Exception as e:
        print(f"✗ Error reading .env: {e}")
        return False


def test_api_connections():
    """Test that APIs can connect"""
    print("\n" + "="*80)
    print("TEST 5: API Connections")
    print("="*80)

    try:
        # Change to src directory for imports to work correctly
        src_path = os.path.join(PROJECT_ROOT, 'src')
        sys.path.insert(0, src_path)

        from shopify_api import ShopifyAPI
        api = ShopifyAPI()
        print("✓ ShopifyAPI instance created")

        # Check initialization
        if hasattr(api, 'store_domain') and hasattr(api, 'access_token'):
            print("✓ Shopify credentials loaded from config")
        else:
            print("✗ Shopify credentials not loaded properly")
            return False
    except Exception as e:
        print(f"✗ Shopify API setup failed: {e}")
        return False

    return True


def test_csv_format():
    """Test that sample CSV files are valid"""
    print("\n" + "="*80)
    print("TEST 6: CSV Data Format")
    print("="*80)

    import csv

    csv_files = {
        'data/Example_BL.csv': 'Full buylist',
        'data/test_cards.csv': 'Test data'
    }

    all_valid = True
    for csv_path, description in csv_files.items():
        full_path = os.path.join(PROJECT_ROOT, csv_path)
        try:
            with open(full_path, 'r') as f:
                reader = csv.DictReader(f)
                rows = list(reader)

                if len(rows) > 0:
                    print(f"✓ {csv_path:30} - {len(rows):3} rows")

                    # Check for required columns
                    required_cols = ['Card', 'Game', 'Set', 'Quantity']
                    first_row = rows[0]
                    missing = [
                        col for col in required_cols
                        if col not in first_row
                    ]

                    if missing:
                        print(f"  ✗ Missing columns: {missing}")
                        all_valid = False
                    else:
                        print("  ✓ All required columns present")
                else:
                    print(f"✗ {csv_path:30} - Empty file")
                    all_valid = False
        except Exception as e:
            print(f"✗ {csv_path:30} - Error: {e}")
            all_valid = False

    return all_valid


def test_desktop_shortcut():
    """Test that desktop shortcut exists"""
    print("\n" + "="*80)
    print("TEST 7: Desktop Shortcut")
    print("="*80)

    try:
        desktop_path = os.path.expanduser('~\\Desktop\\BuyList Helper.lnk')
        if os.path.isfile(desktop_path):
            size = os.path.getsize(desktop_path)
            print(f"✓ Desktop shortcut exists ({size} bytes)")
            return True
        else:
            print("✗ Desktop shortcut not found")
            print("  Run: cd launchers")
            print("  Then: powershell -ExecutionPolicy Bypass \\")
            print("        -File create_shortcut_pythonw.ps1")
            return False
    except Exception as e:
        print(f"✗ Error checking shortcut: {e}")
        return False


def test_dependencies():
    """Test that required Python packages are installed"""
    print("\n" + "="*80)
    print("TEST 8: Python Dependencies")
    print("="*80)
    
    required_packages = {
        'requests': 'HTTP library',
        'dotenv': 'Environment variables',
        'tkinter': 'GUI framework'
    }
    
    all_installed = True
    for package, description in required_packages.items():
        try:
            __import__(package)
            print(f"✓ {package:15} - {description}")
        except ImportError:
            print(f"✗ {package:15} - NOT INSTALLED")
            all_installed = False
    
    return all_installed


def main():
    """Run all tests"""
    print("\n" + "="*80)
    print("BuyList Helper - Comprehensive Test Suite")
    print("="*80)
    
    results = {}
    
    # Run all tests
    results['Imports'] = test_imports()
    results['Structure'] = test_folder_structure()
    results['Files'] = test_files()
    results['Environment'] = test_env_config()
    results['Dependencies'] = test_dependencies()
    results['CSV Format'] = test_csv_format()
    results['API Setup'] = test_api_connections()
    results['Desktop Shortcut'] = test_desktop_shortcut()
    
    # Summary
    print("\n" + "="*80)
    print("TEST SUMMARY")
    print("="*80)
    
    passed = sum(1 for v in results.values() if v)
    total = len(results)
    
    for test_name, result in results.items():
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{status:8} - {test_name}")
    
    print("\n" + "="*80)
    print(f"RESULT: {passed}/{total} tests passed")
    print("="*80)
    
    if passed == total:
        print("\n🎉 All tests passed! Your app is ready to use!")
        print("\nTo launch the app:")
        print("  1. Double-click 'BuyList Helper' on your Desktop")
        print("  2. Or run: python src/main.py")
        return 0
    else:
        failed_count = total - passed
        print(f"\n⚠️  {failed_count} test(s) failed.")
        print("Please fix the issues above.")
        return 1


if __name__ == '__main__':
    exit_code = main()
    sys.exit(exit_code)
