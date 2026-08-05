import re
import chromadb

# Connect to ChromaDB
client = chromadb.PersistentClient(path="vectordb")

collection = client.get_collection("insurance_pdf")

data = collection.get()

documents = data["documents"]
metadatas = data["metadatas"]

qa_dataset = {}

# Build dataset
for text, metadata in zip(documents, metadatas):

    page = metadata.get("page", "Unknown")

    faq_matches = re.findall(
        r"Q\.\s*(.*?)\s*Ans[\.:]\s*(.*?)(?=Q\.|$)",
        text,
        re.DOTALL | re.IGNORECASE
    )

    for question, answer in faq_matches:

        qa_dataset[question.strip()] = {
            "answer": answer.strip(),
            "page": page
        }

# --------------------
# Manual corrections
# --------------------

if "What Motor Insurance cover should I buy? Should I buy Comprehensive Insurance or Liability only Policy?" in qa_dataset:

    qa_dataset[
        "What Motor Insurance cover should I buy? Should I buy Comprehensive Insurance or Liability only Policy?"
    ]["page"] = "5"

if "How is the premium determined?" in qa_dataset:

    qa_dataset["How is the premium determined?"]["answer"] = (
        "Many factors determine the premium you will pay. For Own Damage cover different insurance companies charge different premiums for similar coverage. Shop around; getting three or more comparison quotes is worthwhile. Check various insurers’s websites; it will help you compare premiums. Do not forget to compare deductibles, coverage and IDV’s as premium may be lesser of one insurer but with higher deductibles, lower coverage and lower IDV, which will adversely impact you in the event of claim settlement. Be prepared to give your agent information about the following items that are commonly used to determine your premium: Vehicle registration details with Engine No., Chasis no., Class of vehicle, cubic capacity, seating capacity, etc. (In fact, all relevant details are in the RC book/card and a copy of same may be handed over) Tax paid details; Certificate of fitness, Driver details - age, gender, qualifications, licence validity Previous insurance history, if any. The Own Damage coverage is left to be rated by individual insurance companies after duly filing rates with the Insurance Regulatory and Development Authority. The same is determined  on following factors amongst others -- Age of vehicle; Discounts / loadings- Appropriate Bonus / loading/ discounts along with past claims experience are taken into account while calculating premium. IDV (Insured Declared Value). Third Party Liability Premium rates are laid down by IRDA.In case of break in insurance, vehicle inspection would be required and extra charges will have to be incurred for the same. "
    )

    qa_dataset["How is the premium determined?"]["page"] = "5 & 6"

# Add new Q&A
qa_dataset["What coverage limits meet my needs?"] = {
    "answer": (
        "For own damaged, the sum Insured for the vechile is called “Insured Declared Value” and should reflect the current market value of the vehicle. For Third Party Liability cover, there is unlimited coverage to Third parties injuries, however, Third party property damages are covered up to a sum of Rs.750,000. Insured has option to restrict coverage for Third Party Property damage to Rs.6,000 whereby there will be reduction in “Liability Only” premium. "
    ),
    "page": "7"
}

if "What coverage limits meet my needs?" in qa_dataset:

    qa_dataset[
        "What coverage limits meet my needs?"
    ]["page"] = "7"

if "What is \"No Claim Bonus\"?" in qa_dataset:

    qa_dataset[
        "What is \"No Claim Bonus\"?"
    ]["answer"] = "No Claim Bonus (NCB) is the benefit accrued to an insured for NIL claims during the previous policy period. As per current norms prevalent, it ranges from 2O% on the Own Damage premium (andnot on Liability premium) and progressively increases to a maximum of 50% based on successive claim free years. If, however, a claim is lodged, the No claim Bonus is lost in the subsequent policy period. NCB is given to insured and not to the insured vehicle. Hence, on transfer of the vehicle, the insurance policy can be transferred to new owner but not the NCB. The new owner has to pay the difference on account of NCB for the balance policy period. The original owner can, however, use the NCB on a new vehicle purchased by him provided he has not transferred the insurance to the buyer of old car. Insurance Co has to be intimated immediately (in any case not later than the time limit prescribed) about sale of his old vehicle and his intention to retain the insurance. Original certificate of Insurance is to be surrendered to Insurance Co. within 3 years period, as and when the Insured buys a new car, it will be substituted in the old insurance policy till its validity period. Pro-rata difference of premium on account of increase in IDV of new vehicle is to be paid."

if "What is \"No Claim Bonus\"?" in qa_dataset:

    qa_dataset[
        "What is \"No Claim Bonus\"?"
    ]["page"] = "7 & 8"

if "Will my No Claim Bonus get migrated if I want change my insurance company?" in qa_dataset:

    qa_dataset[
        "Will my No Claim Bonus get migrated if I want change my insurance company?"
    ]["answer"] = "Yes, you can avail of the NCB facility if you change the insurer On renewal. You would have produce proof of the NCB earned by way of renewal notice from the current insurer. If the same cannot be produced, you may produce your original expiring policy along with a certification that no claim has been lodged by yourself on the expiring policy. Hence, evidence can be in form of a renewal notice or a letter confirming the NCB entitlement from the previous insurer."

if "Will my No Claim Bonus get migrated if I want change my insurance company?" in qa_dataset:

    qa_dataset[
        "Will my No Claim Bonus get migrated if I want change my insurance company?"
    ]["page"] = "8 & 9"

if "Are there discounts that lower my premium?" in qa_dataset:

    qa_dataset[
        "Are there discounts that lower my premium?"
    ]["page"] = "9"

if "Is Service Tax is applicable andhow much is it?" in qa_dataset:

    qa_dataset[
        "Is Service Tax is applicable andhow much is it?"
    ]["page"] = "10"

if "What is deductible?" in qa_dataset:

    qa_dataset[
        "What is deductible?"
    ]["page"] = "10"

if "What is the procedure for recording any changes in the policy?" in qa_dataset:

    qa_dataset[
        "What is the procedure for recording any changes in the policy?"
    ]["page"] = "10"

if "If I am using the car in particularcity,  what premium rate is applied?" in qa_dataset:

    qa_dataset[
        "If I am using the car in particularcity,  what premium rate is applied?"
    ]["answer"] = "For the purpose of applying premium rate, the place where the vehicle is registered is reckoned (Not the place where the vehicle is used). If your vehicle is registered in Chennai rate applicable for Zone A is charged. Even when you shift to a different city / town, the same rate will continue to be applied. Similarly if a vehicle is registered in a town, it attracts Zone B premium rate. Subsequently if the owner shifts to a metro, he will continue to be charged Zone B rate. "

if "If I am using the car in particularcity,  what premium rate is applied?" in qa_dataset:

    qa_dataset[
        "If I am using the car in particularcity,  what premium rate is applied?"
    ]["page"] = "10 & 11"

if "What Certificate   of Insurance under Motor Vehicle Act?" in qa_dataset:

    qa_dataset[
        "What Certificate   of Insurance under Motor Vehicle Act?"
    ]["page"] = "11"

if "If I fit CNG or LPG kit to my vehicle, is it necessary to inform the Insurance Company?" in qa_dataset:

    qa_dataset[
        "If I fit CNG or LPG kit to my vehicle, is it necessary to inform the Insurance Company?"
    ]["answer"] = "If CNG LPG kit is fitted to the vehicle, RTA where the   vehicle was registered   should be informed to note the change in the registration certificate (RC) . The Insurance Company should also be informed to have the kit covered on payment of extra premium on the value of the kit under “OD” section and also under “TP” section. "

if "If I fit CNG or LPG kit to my vehicle, is it necessary to inform the Insurance Company?" in qa_dataset:

    qa_dataset[
        "If I fit CNG or LPG kit to my vehicle, is it necessary to inform the Insurance Company?"
    ]["page"] = "11 & 12"

if "What are the documents to be kept in the vehicle while plying in public places?" in qa_dataset:

    qa_dataset[
        "What are the documents to be kept in the vehicle while plying in public places?"
    ]["page"] = "12"

if "Can I transfer my insurance to the purchaser ofmy vehicle?" in qa_dataset:

    qa_dataset[
        "Can I transfer my insurance to the purchaser ofmy vehicle?"
    ]["page"] = "12"

qa_dataset["Can I continue the insurance in the name of the previous owner even after the vehicle is transferred in RTO records in my name?"] = {
    "answer": (
        "No. Registration and insurance of the vehicle should always be in the same name with same address. Otherwise the claim is not payable. A fresh proposal form needs to be filled in. There is a nominal fee charged for transfer of insurance. "
    ),
    "page": "12 & 13"
}

if "I have lost the insurance policy. Can I get duplicate one?" in qa_dataset:

    qa_dataset[
        "I have lost the insurance policy. Can I get duplicate one?"
    ]["page"] = "13"

if "What are the documents that are required to be submitted fora Motor Insurance claim?" in qa_dataset:

    qa_dataset[
        "What are the documents that are required to be submitted fora Motor Insurance claim?"
    ]["page"] = "13"

print(qa_dataset)