"""
Test script to verify all installations
"""
import sys

def test_python():
    print(f"✓ Python version: {sys.version}")
    assert sys.version_info >= (3, 10), "Python 3.10+ required"
    print("✓ Python version OK")

def test_imports():
    """Test if all major libraries are installed"""
    libraries = [
        'pandas',
        'numpy',
        'sklearn',
        'xgboost',
        'tensorflow',
        'fastapi',
        'psycopg2',
        'kafka',
        'mlflow',
        'shap',
        'langchain'
    ]
    
    print("\nTesting library imports:")
    for lib in libraries:
        try:
            __import__(lib)
            print(f"✓ {lib}")
        except ImportError as e:
            print(f"✗ {lib} - NOT INSTALLED")
            print(f"  Error: {e}")

def test_directories():
    """Test if directory structure is correct"""
    import os
    
    print("\nTesting directory structure:")
    dirs = ['data', 'notebooks', 'src', 'tests', 'infrastructure', 'docs']
    
    for dir_name in dirs:
        if os.path.exists(dir_name):
            print(f"✓ {dir_name}/ exists")
        else:
            print(f"✗ {dir_name}/ missing")

if __name__ == "__main__":
    print("=" * 50)
    print("MEDCHAIN SENTINEL - SETUP TEST")
    print("=" * 50)
    
    test_python()
    test_imports()
    test_directories()
    
    print("\n" + "=" * 50)
    print("Setup test complete!")
    print("=" * 50)