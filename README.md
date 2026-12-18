# Germany Grid Carbon Forecast: Finding the Cleanest Hours of Tomorrow
In this project I aimed finding the cleanest hours for citizens who is living in Germany for support a greener energy with using time series. Cleanest hours mean low carbon intensity hours like less fossil fuel , high renewable energy hours for electronic products(electrical car charging,washing or dishwasher,water heater etc.). My business question is ,  Can people  use the same amount of electricity at cleaner hours? .  Idea for solution is if electric car charging, dishwasher or washing machine hours moves to available clean hours , Germany will get low emission levels . That’s why we need to know tomorrows Carbon Intensity from yesterday.
## Data sources
Energy-Charts API : https://api.energy-charts.info/
Open-Meteo Historical Forecast API: https://open-meteo.com/en/docs/historical-forecast-api

## Result
Final model is Tuned Lightgbm and result is 32.68 MAE and 41.31 RMSE , R squared is 0.87
Tuned Lightgbm error is lower than naive 24h around 54% 
