#
#
# Preethi Devarapalli
# Final Project - Labellint
#
# Labellintlib.py - own library for Labellint
#
#

# The library has the constants, the classes adn the function the main program will use
# All the rules are simplifed based on guidelines, not approved regulatory advice

# constants
GREEN = "GREEN"
YELLOW = "YELLOW"
RED = "RED"

# a score from 0 to 100, at or above these limit is the verdict changes
YELLOW_LIMIT = 30
RED_LIMIT = 70

# phrases: risk points based on regions
# I put more points on the words that sound like drug claims
US_RULES = {"treats": 90, "treat": 90, "treating": 90, "cures": 90, "prevents": 85,
            "heals": 85, "heal": 85, "healing": 85,
            "recovers": 80, "recover": 80, "recovery": 80, "recovering": 80,
            "eczema": 90, "psoriasis": 90,
            "restores cellular": 85, "repairs": 75, "repair": 75, "repairing": 75,
            "stimulates collagen": 75, "clinically proven": 40,
            "protects against uv": 40, "supports the skin barrier": 35,
            "anti-aging": 30}

# Canada is stricter on a lot of these (from the Health Canada guidelines copy-pasted)
CA_RULES = {"treats": 90, "treat": 90, "treating": 90, "cures": 90, "heals": 85, "heal": 85, "healing": 85,
            "recovers": 80, "recover": 80, "recovery": 80, "recovering": 80,
            "prevents": 80,
            "eczema": 90, "psoriasis": 90, "rosacea": 90,
            "cellular": 85, "repairs damaged": 75, "repairs skin": 75,
            "repairs the skin": 75, "repairs damage": 75, "repairing damage": 75,
            "repair": 75, "repairing": 75,
            "repairs the skin's moisture barrier": 75,
            "repairs the skins moisture barrier": 75,
            "scars": 75, "eliminates age spots": 80,
            "clears skin": 85, "anti-blemish": 85, "anti-acne": 85,
            "spf": 85, "sunscreen": 85, "uva": 85, "uvb": 85,
            "protects against uv": 85,
            "promotes health": 80,
            "medicinal": 80, "therapeutic": 80,
            "stimulates collagen": 75,
            "clinically proven": 40, "clinically tested": 40,
            "anti-aging": 30}

# these ones are approved in Canada so I take them out before scoring
CA_SAFE = ["heals dry skin", "heal dry skin",
           "repairs dry skin", "repair dry skin",
           "improves the look of acne scars", "look of acne scars",
           "protect the skin's moisture barrier",
           "protects the skin's moisture barrier",
           "replenish the skin's moisture barrier",
           "replenishes the skin's moisture barrier",
           "protect the skins moisture barrier",
           "protects the skins moisture barrier",
           "replenish the skins moisture barrier",
           "replenishes the skins moisture barrier"]

# EU and UK are close so the lists look similar
EU_RULES = {"treats": 90, "treat": 90, "treating": 90, "cures": 90, "heals": 80, "heal": 80, "healing": 80,
            "recovers": 75, "recover": 75, "recovery": 75, "recovering": 75,
            "eczema": 90, "psoriasis": 90,
            "restores cellular": 60, "repairs": 50, "repair": 50, "repairing": 50,
            "stimulates collagen": 70, "clinically proven": 55,
            "protects against uv": 30, "supports the skin barrier": 30,
            "anti-aging": 30}

UK_RULES = {"treats": 90, "treat": 90, "treating": 90, "cures": 90, "heals": 80, "heal": 80, "healing": 80,
            "recovers": 75, "recover": 75, "recovery": 75, "recovering": 75,
            "eczema": 90, "psoriasis": 90,
            "restores cellular": 60, "repairs": 50, "repair": 50, "repairing": 50,
            "stimulates collagen": 70, "clinically proven": 50,
            "protects against uv": 30, "supports the skin barrier": 30,
            "anti-aging": 30}

# Region class
class Region:
    def __init__(self, name, rules, okPhrases):
        self.name = name
        self.rules = rules
        self.okPhrases = okPhrases

    # getter for name
    def getName(self):
        return self.name

    # looking for the risky phrases in the claim
    # I put spaces around so "heal" does not match inside "healthy"
    def findPhrases(self, claim):
        for ok in self.okPhrases:
            claim = claim.replace(ok, " ")
        found = {}
        padded = " " + claim + " "
        for phrase in self.rules:
            needle = " " + phrase + " "
            if needle in padded:
                found[phrase] = self.rules[phrase]
        return found

    # scoring - take the highest points found
    def check(self, claim, productType):
        score = 0
        found = self.findPhrases(claim)
        for phrase in found:
            if found[phrase] > score:
                score = found[phrase]
        return score

# the four region classes inherit from Region
class USRegion(Region):
    def __init__(self):
        Region.__init__(self, "US", US_RULES, [])

# sunscreen gets extra classification (FDA)
    def check(self, claim, productType):
        score = Region.check(self, claim, productType)
        if productType == "Sunscreen":
            score = score + 20
            if score < YELLOW_LIMIT:
                score = YELLOW_LIMIT
        if score > 100:
            score = 100
        return score

class CARegion(Region):
    def __init__(self):
        Region.__init__(self, "CA", CA_RULES, CA_SAFE)

    # sunscreen also gets extra points in canada
    def check(self, claim, productType):
        score = Region.check(self, claim, productType)
        if productType == "Sunscreen":
            score = score + 20
            if score < YELLOW_LIMIT:
                score = YELLOW_LIMIT
        if score > 100:
            score = 100
        return score

class EURegion(Region):
    def __init__(self):
        Region.__init__(self, "EU", EU_RULES, [])

class UKRegion(Region):
    def __init__(self):
        Region.__init__(self, "UK", UK_RULES, [])

# Stack class - the data strcuture I use for the fix-it list
class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        return self.items.pop()

    def isEmpty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)

# turn a score into green yellow or red
def getVerdict(score):
    if score >= RED_LIMIT:
        return RED
    elif score >= YELLOW_LIMIT:
        return YELLOW
    else:
        return GREEN

# make one object for each region
def makeRegions():
    regions = {}
    regions["US"] = USRegion()
    regions["CA"] = CARegion()
    regions["EU"] = EURegion()
    regions["UK"] = UKRegion()
    return regions

# add one to a counter in a dictionary
def addCount(counts, key):
    if key in counts:
        counts[key] = counts[key] + 1
    else:
        counts[key] = 1
