
import requests

# Independently constructed test data
payload = {
    "URLLength": 85,
    "DomainLength": 22,
    "IsDomainIP": 0,
    "TLD": "com",
    "URLSimilarityIndex": 12.5,
    "CharContinuationRate": 0.35,
    "TLDLegitimateProb": 0.15,
    "URLCharProb": 0.08,
    "TLDLength": 3,
    "NoOfSubDomain": 4,
    "HasObfuscation": 1,
    "NoOfObfuscatedChar": 8,
    "ObfuscationRatio": 0.12,
    "NoOfLettersInURL": 45,
    "LetterRatioInURL": 0.53,
    "NoOfDegitsInURL": 10,
    "DegitRatioInURL": 0.12,
    "NoOfEqualsInURL": 3,
    "NoOfQMarkInURL": 2,
    "NoOfAmpersandInURL": 4,
    "NoOfOtherSpecialCharsInURL": 12,
    "SpacialCharRatioInURL": 0.25,
    "IsHTTPS": 0,
    "LineOfCode": 15,
    "LargestLineLength": 250,
    "HasTitle": 1,
    "DomainTitleMatchScore": 0.1,
    "URLTitleMatchScore": 0.05,
    "HasFavicon": 0,
    "Robots": 0,
    "IsResponsive": 0,
    "NoOfURLRedirect": 3,
    "NoOfSelfRedirect": 2,
    "HasDescription": 0,
    "NoOfPopup": 5,
    "NoOfiFrame": 4,
    "HasExternalFormSubmit": 1,
    "HasSocialNet": 0,
    "HasSubmitButton": 1,
    "HasHiddenFields": 1,
    "HasPasswordField": 1,
    "Bank": 0,
    "Pay": 0,
    "Crypto": 0,
    "HasCopyrightInfo": 0,
    "NoOfImage": 2,
    "NoOfCSS": 1,
    "NoOfJS": 8,
    "NoOfSelfRef": 1,
    "NoOfExternalRef": 25,
    "NoOfEmptyRef": 10,
    "NoOfOtherRef": 5
}

# Send POST request
response = requests.post(
    "http://127.0.0.1:8000/predict",
    json=payload
)

print("Status Code:", response.status_code)
print("Response:")
print(response.json())
