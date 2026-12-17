import os
import pandas as pd
from geopy.geocoders import OpenCage
from geopy.distance import geodesic
import numpy as np


# Loading crosschecked CSV into a DataFrame

# Initialize OpenCage geocoder. The key is read from the environment, never stored in code:
#   export OPENCAGE_API_KEY=your_key
geolocator = OpenCage(api_key=os.environ["OPENCAGE_API_KEY"])

# Example address to geocode
location = "KOFAR DOGO MAI KEMI II, DOGO NINI, POTISKUM, YOBE, Nigeria"
# Geocode the address
location = geolocator.geocode(location)

if location:
    print(location.latitude, location.longitude)
else:
    print("Location not found.")
