#
#
# Preethi Devarapalli
# Final Project - Labellint
#

# makeclaims.py - make the data file claims.txt 
# Each line is: product type, the markets, and claims (seperate tabs)

import random

productTypes = ["Sunscreen", "Serum", "Nigh cream", "Cleanser", "Acne treatment",
                "Moisturizer"]

marketChoice = ["US", "CA", "EU", "UK", "US,CA", "EU,UK", "US,EU", "US,CA,UK,EU",
                "US,CA,EU, UK", "CA,UK"]

# the base claims, mix of safe, boarderline and risky wording
baseClaims = ["Moisturizes dry skin", "Reduces the look of fine lines", "Gently cleanses without stripping",
              "Leaves skin feeling soft and smooth", "Hydrates for 24 hours", "Dermatologist tested", "Frangrance free formula",
              "Brightens the look of dull skin", "Clinically proven to hydrate", "Stimulates collagen production",
              "Stimulates collagen production", "Supports the skin barrier", "Anti-aging formula", "protects against UV damage",
              "Repairs damaged skin cells", "Repairs skin barrier", "Anti-aging formula",
              "Protects against UV damage", "Repairs damaged skin cells", "Repairs skin barrier",
              "Anti-aging formula", "Protects against UV damage", "Repairs skin barrier", "Treats acne",
              "Restores cellular structure", "Clinically heals eczema", "Cures breakouts", "Heals scars", "Relieves psoriasis",
              "Repairs dry skins", "Heals dry skin", "Reduces scars", "Prevents breakouts",
              "Organic formula", "Alcohol-free"]

endings = ["", "", "", " in 7 days", " with hyaluronic acid", " for sensitive skin", " every day"]

outFile = open("claims.txt", "w")

for i in range(12000):
    product = random.choice(productTypes)
    markets =  random.choice(marketChoice)
    claim = random.choice(baseClaims)+ random.choice(endings)
    outFile.write(product + "\t" + markets + "\t" + claim + "\n")

outFile.close()
print("claims.txt was made") 
