import os
import sys

def main():
    print("==================================================")
    print(" 🧵 Garment Productivity Analytics Pipeline ")
    print("==================================================\n")
    
    
    current_dir = os.path.dirname(os.path.abspath(__file__))
    data_path = os.path.join(current_dir, '..', 'data', 'cleaned_garment_productivity.csv')
    

    if not os.path.exists(data_path):
        print(f"❌ Error: Cleaned data file not found at {data_path}")
        sys.exit(1)
        
    print("✔ Cleaned dataset detected successfully.")
    
    
    print("\n[Step 1/2] Generating EDA Visualizations & Saving Reports...")
    try:
        import eda_analysis
        print("✔ EDA Analysis executed successfully!")
    except Exception as e:
        print(f"❌ Error running EDA Analysis: {e}")
        sys.exit(1)
        

    print("\n==================================================")
    print("🎉 Pipeline Completed Successfully!")
    print("📊 Next Step: Open 'garment_productivity_dashboard.pbix' in Power BI Desktop.")
    print("==================================================")

if __name__ == "__main__":
    main()