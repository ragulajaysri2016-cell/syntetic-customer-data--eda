"""
Master script to run the complete project workflow.
This script executes data generation and analysis in sequence.
"""

import subprocess
import sys
import os

def print_header(message):
    """Print a formatted header."""
    print("\n" + "="*80)
    print(f"  {message}")
    print("="*80 + "\n")

def run_script(script_name, description):
    """Run a Python script and handle errors."""
    print_header(description)
    
    try:
        result = subprocess.run(
            [sys.executable, script_name],
            check=True,
            capture_output=False,
            text=True
        )
        print(f"\n✅ {script_name} completed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Error running {script_name}")
        print(f"Error details: {e}")
        return False
    except FileNotFoundError:
        print(f"\n❌ Script not found: {script_name}")
        print("Please ensure all project files are in the current directory.")
        return False

def check_dependencies():
    """Check if required packages are installed."""
    print_header("Checking Dependencies")
    
    required_packages = ['pandas', 'numpy', 'matplotlib', 'seaborn', 'scipy']
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
            print(f"✅ {package} is installed")
        except ImportError:
            print(f"❌ {package} is NOT installed")
            missing_packages.append(package)
    
    if missing_packages:
        print("\n" + "!"*80)
        print("  MISSING DEPENDENCIES DETECTED")
        print("!"*80)
        print(f"\nPlease install missing packages:")
        print(f"  pip install {' '.join(missing_packages)}")
        print("\nOr install all dependencies:")
        print("  pip install -r requirements.txt")
        return False
    
    print("\n✅ All dependencies are installed!")
    return True

def main():
    """Main execution function."""
    print_header("EXPLORATORY DATA ANALYSIS PROJECT - COMPLETE WORKFLOW")
    
    print("This script will:")
    print("  1. Check dependencies")
    print("  2. Generate synthetic dataset")
    print("  3. Run complete exploratory data analysis")
    print("  4. Create visualizations")
    print("  5. Display summary")
    
    input("\nPress Enter to begin...")
    
    # Step 1: Check dependencies
    if not check_dependencies():
        print("\n⚠️  Please install dependencies before continuing.")
        return
    
    # Step 2: Generate data
    if not run_script('data_generator.py', 'STEP 1: Generating Synthetic Dataset'):
        print("\n⚠️  Data generation failed. Please check data_generator.py")
        return
    
    # Step 3: Run analysis
    if not run_script('exploratory_analysis.py', 'STEP 2: Running Exploratory Data Analysis'):
        print("\n⚠️  Analysis failed. Please check exploratory_analysis.py")
        return
    
    # Final summary
    print_header("PROJECT EXECUTION COMPLETE!")
    
    print("📊 Generated Files:")
    files = [
        'customer_transactions.csv',
        'histogram_transaction_amount.png',
        'barchart_product_category.png',
        'boxplot_amount_by_region.png'
    ]
    
    for filename in files:
        if os.path.exists(filename):
            print(f"  ✅ {filename}")
        else:
            print(f"  ❌ {filename} (not found)")
    
    print("\n📖 Documentation Files:")
    docs = ['README.md', 'PROJECT_SUMMARY.md', 'requirements.txt']
    for doc in docs:
        if os.path.exists(doc):
            print(f"  ✅ {doc}")
    
    print("\n" + "="*80)
    print("  🎉 All tasks completed successfully!")
    print("="*80)
    print("\nNext steps:")
    print("  • Review the console output above for statistical insights")
    print("  • Open the PNG files to view visualizations")
    print("  • Read README.md for project documentation")
    print("  • Read PROJECT_SUMMARY.md for detailed analysis")
    print("\n")

if __name__ == "__main__":
    main()
