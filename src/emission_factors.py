# Emission Factors

# I need to convert fuel to electric because UBA documents have (kg CO₂/TJ) but we need g CO₂/kWh

def fuel_to_electric(kgTJ,efficiency):
    electric = (kgTJ * 0.0036) / efficiency
    return electric
# test in notebooks/build_dataset.ipynb
# FINDINGS !    
# There is no documentation for the efficiency values
# So I checked the share of the categories without documented emission factors. They are 5 columns in total and make up only about 6.7% of production.
# This means their effect on the CI is small.
# 5 cols = oil, coal derived gas, pumped storage, Others, Waste
    
# I got real values from IPCC ANNEX III, Table A.III.2, lifecycle median
EF = {
    "Nuclear": 12, # IPCC: Nuclear
    "Hydro Run-of-River": 24, # IPCC Hydropower
    "Biomass": 230, # IPCC: Biomass dedicated
    "Fossil brown coal / lignite": 820,  # IPCC: Coal PC (no separate lignite row)
    "Fossil hard coal": 820, # IPCC: Coal PC
    "Fossil oil": 700,  # ASSUMPTION: no documented factor
    "Fossil coal-derived gas": 700, # ASSUMPTION
    "Fossil gas": 490, # IPCC Gas Combined Cycle
    "Geothermal": 38,  # IPCC: Geothermal
    "Hydro water reservoir": 24,  # IPCC Hydropower
    "Hydro pumped storage": 250, # ASSUMPTION
    "Others": 250, # ASSUMPTION
    "Waste": 250, # ASSUMPTION
    "Wind offshore": 12, # IPCC: Wind offshore
    "Wind onshore": 11, # IPCC: Wind onshore
    "Solar": 48, # IPCC Solar PV utility
}