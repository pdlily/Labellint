#
#
# Preethi Devarapalli
# Final Project - Labellint
#
# Llabellint.py - the main program
#
#

# Read claims.txt, scores each claim for each target market, writes the results
# Path to: labellint_result.txt and the report card to report_card.txt

import time
from labellintlib import makeRegions, getVerdict, addCount, Stack
from labellintlib import GREEN, YELLOW, RED, RED_LIMIT

print ("\nThis is the Labellint program\n")

start = time.time()

# One object for each region, kept in the dictionary
regions = makeRegions()

# Counters for the report card
total = 0
riskTotal = 0
verdictCounts = {}
redByRegion = {}
redByProduct = {}
productTotals = {}
triggers = {}

# The fix-it list is a stack, seen keeps the same from being added twice
fixList = Stack()
seen = {}

inFile = open("claims.txt", "r")
outFile = open("labellint_results.txt", "w")
outFile.write("product\tmarkets\tclaims\tverdict\tscores\n")

# Has to go through the file one claim at a time
for line in inFile:
    line = line.strip()
    if line != "":
        pieces = line.split("\t")
        productType = pieces[0]
        markets = pieces[1].split(",")
        claim = pieces[2]
        text = claim.lower()

        worst = 0
        scoreText = ""
        for m in markets:
            m = m.strip()
            region = regions[m]
            score = region.check(text, productType)
            scoreText = scoreText + m + "=" + str(score) + " "
            if score > worst:
                worst = score

            if score >= RED_LIMIT:
                addCount(redByRegion, m)
                found = region.findPhrases(text)
                for phrase in found:
                    if found[phrase] >= RED_LIMIT:
                        addCount(triggers, phrase)

        verdict = getVerdict (worst)

        # Update the counters
        total = total + 1
        riskTotal = riskTotal + worst
        addCount(verdictCounts, verdict)
        addCount(productTotals, productType)
        if verdict == RED:
            addCount(redByProduct, productType)
            if claim not in seen:
                seen[claim] = True
                fixList.push(claim + "(" + productType + "," + pieces[1] + ")")
        outFile.write(productType + "\t" + pieces[1] + "\t" + claim + "\t" + verdict + "\t" + scoreText + "\n")

inFile.close()
outFile.close()

elapsed = time.time() - start

# Building the report card
report = []
report.append("LABELLINT REPORT CARD")
report.append("*********************")
report.append("Claim checked: " + str(total))

for v in [GREEN, YELLOW, RED]:
    count = 0
    if v in verdictCounts:
        count = verdictCounts[v]
    report.append(v + ":" + str(count) + "("+str(round(count/total*100, 1))+ "%)")

healthScore = 100 - round(riskTotal / total)
report.append("\nOverall health score: " + str(healthScore) + "/100")

report.append("\nRed flags by region: ")
for r in ["US", "CA", "EU", "UK"]:
    count = 0
    if r in redByRegion:
        count = redByRegion[r]
    report.append(" " + r + ": " + str(count))

report.append("\nRed claims by product type")
for p in productTotals:
    count = 0
    if p in redByProduct:
        count = redByProduct[p]
    report.append(" " + p + ": " + str(round(count / productTotals[p] * 100, 1)) + "% red")

# Rank the trigger phrases, most red flags first
ranked = []
for phrase in triggers:
    ranked.append([triggers[phrase], phrase])
ranked.sort()
ranked.reverse()
report.append("\nTop trigger phrases: ")
for i in range(5):
    if i < len(ranked):
        report.append("  " + str(i + 1) + ". " + ranked[i][1] + " (" + str(ranked[i][0]) + " red flags)")

# The fix-it list, pop the first 10 off the stack
report.append("\nFix-it list (red claims to fix first):")
c = 0
while not fixList.isEmpty() and c < 10:
    c = c + 1
    report.append(" " + str(c) + ". " + fixList.pop())

report.append("\nChecked in " + str(round(elapsed, 2)) + " seconds")

# Result and saving into the a file
reportFile = open("report_card.txt", "w")
for line in report:
    print(line)
    reportFile.write(line + "\n")
reportFile.close()


# Claim Grader table - same idea as my slide (claim vs US CA EU UK)
# I score a few example claims with the region objects I already have
graderClaims = ["skin looks healthy",
                "treat acne",
                "repairs dry skin",
                "replenishes the skin's moisture barrier",
                "repairs the skin's moisture barrier"]

print("\nClaim Grader")
print("Claim\tUS\tCA\tEU\tUK")
graderFile = open("claim_grader.txt", "w")
graderFile.write("Claim\tUS\tCA\tEU\tUK\n")

for gClaim in graderClaims:
    gText = gClaim.lower()
    row = gClaim
    for gName in ["US", "CA", "EU", "UK"]:
        gRegion = regions[gName]
        gScore = gRegion.check(gText, "Serum")
        gColor = getVerdict(gScore)
        row = row + "\t" + gColor
    print(row)
    graderFile.write(row + "\n")

graderFile.close()
print("(also saved in claim_grader.txt)\n")


# after the report I let the user type a claim and check it
# tips dictionary - safer wording if its yellow or red
tips = {}
tips["treats"] = "try: helps improve the look of blemishes"
tips["treat"] = "try: helps improve the look of blemishes"
tips["treating"] = "try: helps improve the look of blemishes"
tips["cures"] = "try: helps clear the look of breakouts"
tips["heals"] = "try: helps dry looking skin feel better"
tips["heal"] = "try: helps dry looking skin feel better"
tips["healing"] = "try: helps dry looking skin feel better"
tips["recover"] = "try: helps skin look rested"
tips["recovers"] = "try: helps skin look rested"
tips["recovery"] = "try: helps skin look rested"
tips["recovering"] = "try: helps skin look rested"
tips["prevents"] = "try: helps reduce the look of future breakouts"
tips["repairs"] = "try: supports the look of the skin barrier"
tips["repair"] = "try: supports the look of the skin barrier"
tips["repairing"] = "try: supports the look of the skin barrier"
tips["repairs damaged"] = "try: supports the look of the skin barrier"
tips["repairs skin"] = "try: supports the look of the skin barrier"
tips["repairs the skin"] = "try: supports the look of the skin barrier"
tips["repairs damage"] = "try: supports the look of the skin barrier"
tips["repairing damage"] = "try: supports the look of the skin barrier"
tips["repairs the skin's moisture barrier"] = "try: protects the skin's moisture barrier"
tips["repairs the skins moisture barrier"] = "try: protects the skin's moisture barrier"
tips["restores cellular"] = "try: helps skin look smoother"
tips["cellular"] = "try: helps skin look smoother"
tips["eczema"] = "try: for dry sensitive looking skin"
tips["psoriasis"] = "try: for dry flaky looking skin"
tips["rosacea"] = "try: for redness prone skin"
tips["scars"] = "try: reduces the look of marks"
tips["stimulates collagen"] = "try: helps skin look firmer"
tips["clinically proven"] = "try: clinically tested for hydration"
tips["clinically tested"] = "try: tested for hydration"
tips["protects against uv"] = "try: helps defend skin from the look of sun stress"
tips["supports the skin barrier"] = "try: helps skin feel protected"
tips["anti-aging"] = "try: helps reduce the look of fine lines"
tips["anti-acne"] = "try: helps improve the look of blemishes"
tips["anti-blemish"] = "try: helps improve the look of blemishes"
tips["clears skin"] = "try: helps skin look clearer"
tips["eliminates age spots"] = "try: helps fade the look of dark spots"
tips["promotes health"] = "try: helps skin feel cared for"
tips["medicinal"] = "try: take out medicinal wording"
tips["therapeutic"] = "try: take out therapeutic wording"
tips["spf"] = "only use this on a sunscreen"
tips["sunscreen"] = "only use this on a sunscreen"
tips["uva"] = "only use this on a sunscreen"
tips["uvb"] = "only use this on a sunscreen"

print("\nClaim challenge")
print("Type a claim. You can type a different one each time.")
print("Empty claim line to stop.\n")

keepGoing = True
while keepGoing:
    claim = input("Claim: ")
    claim = claim.strip()
    if claim == "":
        keepGoing = False
        print("Done.")
    else:
        productType = input("Product type (Enter for Serum): ")
        productType = productType.strip()
        if productType == "":
            productType = "Serum"
        elif productType.lower() == "sunscreen" or productType.lower() == "suncreen":
            productType = "Sunscreen"

        # same split I used for markets in the file loop
        # people might type CA and EU so I turn "and" into a comma
        marketLine = input("Regions (US CA EU UK). Ex: US or CA,EU : ")
        marketLine = marketLine.strip()
        if marketLine == "":
            marketLine = "US,CA,EU,UK"
        marketLine = marketLine.replace(" and ", ",")
        marketLine = marketLine.replace(" AND ", ",")
        marketLine = marketLine.replace(" And ", ",")

        chosen = []
        pieces = marketLine.split(",")
        for p in pieces:
            name = p.strip().upper()
            if name in regions:
                chosen.append(name)
            elif name != "":
                print("dont know that region: " + p.strip())

        if len(chosen) == 0:
            print("no good regions so I will use all 4")
            chosen = ["US", "CA", "EU", "UK"]

        text = claim.lower()
        words = text.split()

        # make a string of the regions for printing
        regionText = ""
        for i in range(len(chosen)):
            if i == 0:
                regionText = chosen[i]
            else:
                regionText = regionText + ", " + chosen[i]

        print("")
        print("Claim: " + claim)
        print("Product type: " + productType)
        print("Regions: " + regionText)

        worst = 0
        worstNames = ""
        tipPhrase = ""
        tipPoints = -1

        for name in chosen:
            region = regions[name]
            found = region.findPhrases(text)

            # if they only typed one word, see if its inside a rule phrase
            if len(found) == 0 and len(words) == 1:
                for phrase in region.rules:
                    if words[0] in phrase:
                        found[phrase] = region.rules[phrase]

            checkText = text
            for phrase in found:
                checkText = checkText + " " + phrase
            score = region.check(checkText, productType)
            color = getVerdict(score)

            print(name + ": " + color + " (" + str(score) + ")")

            for phrase in found:
                if found[phrase] > tipPoints:
                    tipPoints = found[phrase]
                    tipPhrase = phrase

            if score > worst:
                worst = score
                worstNames = name
            elif score == worst and score > 0:
                worstNames = worstNames + ", " + name

        worstColor = getVerdict(worst)
        tipText = ""
        print("")
        if worstColor == GREEN:
            verdictText = "COMPLIANT"
            print("Verdict: COMPLIANT")
            print("Level: GREEN")
        elif worstColor == YELLOW:
            verdictText = "BORDERLINE"
            print("Verdict: BORDERLINE")
            print("Level: YELLOW")
            print("Strongest in: " + worstNames)
            if tipPhrase in tips:
                tipText = tips[tipPhrase]
            else:
                tipText = "try: make it about look or feel"
            print("Rewrite tip: " + tipText)
        else:
            verdictText = "NON-COMPLIANT"
            print("Verdict: NON-COMPLIANT")
            print("Level: RED")
            print("Strongest in: " + worstNames)
            if tipPhrase in tips:
                tipText = tips[tipPhrase]
            else:
                tipText = "try: take out the treatment wording"
            print("Rewrite tip: " + tipText)

        # also show this claim in the same table layout as the Claim Grader
        print("Claim\tUS\tCA\tEU\tUK")
        tableRow = claim
        for gName in ["US", "CA", "EU", "UK"]:
            gRegion = regions[gName]
            found = gRegion.findPhrases(text)
            if len(found) == 0 and len(words) == 1:
                for phrase in gRegion.rules:
                    if words[0] in phrase:
                        found[phrase] = gRegion.rules[phrase]
            checkText = text
            for phrase in found:
                checkText = checkText + " " + phrase
            gScore = gRegion.check(checkText, productType)
            tableRow = tableRow + "\t" + getVerdict(gScore)
        print(tableRow)

        # history file - I use append so older checks stay
        when = time.strftime("%Y-%m-%d %H:%M:%S")
        histFile = open("claim_history.txt", "a")
        histFile.write(when + "\t" + claim + "\t" + productType + "\t" +
                       regionText + "\t" + verdictText + "\t" +
                       worstColor + "\t" + str(worst) + "\t" + tipText + "\n")
        histFile.close()
        print("wrote to claim_history.txt")
        print("")
