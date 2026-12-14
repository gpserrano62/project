# IST356 Project

Which NYC Subway line is the most delayed? (from 2020-present)
This pipeline I created cleans the data I have from the MTA subway delay data and dislpays the amount of delays per line, and what the main causes for the delays are. This is shown through both a barplot and a heatmap, which can be filtered by category of choice. 

## Data

- MTA Subway Trains Delayed: Beginning 2020 --> https://data.ny.gov/Transportation/MTA-Subway-Trains-Delayed-Beginning-2020/9zbp-wz3y/about_data 
- Contains the different lines, number of delayed trains per line, the amount per month, weekday or weekend, and what caused the delay. 

## Install and Run

1. Clone the repo:
   ```
   git clone https://github.com/gpserrano62/project
   cd project
   ```
2. Install requirements:
   ```
   pip install -r requirements.txt
   ```
3. Check if the CSV `MTA_Subway_Trains_Delayed__Beginning_2020_20261213.csv` is in `data/raw/`.

4. Run the pipeline:
   ```
   python code/pipeline.py
   ```
5. Open the Streamlit:
   ```
   python -m streamlit run code/full_running.py
   ```
6. Run the tests:
   ```
   python -m pytest
   ```
 
 ## AI Use

 I used Claude to help throughout some points of this project. The main parts I needed help with were creating some code and tests. The specific code I was struggling most with was in my second exploration and displaying the rows lost, partial lines of the barlplot and heat map, and the smoke test for the pipeline. I checked and ran everything myself, and made sure I understood how each part that Claude gave worked. I did have to tweak the AI for parts of how it displayed the heat map at first. 