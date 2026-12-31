"""CLI for Table Extractor Agent. Mock/offline by default."""
import argparse
from table_extractor_agent import run_demo

def main():
    ap=argparse.ArgumentParser(description="Table Extractor Agent")
    ap.add_argument("--demo",action="store_true",help="run the offline mock demo (default)")
    ap.parse_args()
    print(run_demo())

if __name__=="__main__":
    main()
