from django.shortcuts import render,redirect
from django.http import HttpResponse
import random
from phonenumbers import carrier,geocoder,NumberParseException, is_valid_number, parse, region_code_for_number,PhoneNumberType,number_type
from .forms import numbersform
from .models import numb
import requests






NXX=['208','212','305','306','316','317',"481","512",'553','565','572']
NXX312=['889','951','883','840','850','868','847','986','287','340']
NXX480=['806','853','875','876','906','913','931','942','953',]
NXX209=['200','202','204','207','233','240','244','246','251','261','263','269','270']
NXX505=['206','209','218','219','225','228','231','235','238','239','240','259']
NXX907=['201','202','203','204','205','213','219','308','317','379','390',]
NXX303=['434','437','472','502','507','520','522','525','548','549','550','564','587','591','594','596','598','641','656','667']
NXX203=['843','856','858','868','875','885','893','906','909','913','915','980','984','993']
    


def randomnumbergen(AmountGen, Areacode, countrycode):
        
    generated_numbers = []
    for _ in range(AmountGen):
        if (Areacode==312):
            second = str(random.choice(NXX312))
            # second = str(random.randint(418, 970)).zfill(3)
        elif(Areacode==480):
            second = str(random.choice(NXX480))
        elif(Areacode==209):
            second = str(random.choice(NXX209))
        elif(Areacode==505):
            second = str(random.choice(NXX505))
        elif(Areacode==907):
            second = str(random.choice(NXX907))
        elif(Areacode==303):
            second = str(random.choice(NXX303))
        elif(Areacode==203):
            second = str(random.choice(NXX203))
        
        else:
            second = str(random.choice(NXX))


        # second = str(random.randint(200, 999)).zfill(3)
        # second=random.choice(NXX)
            
        last = str(random.randint(1, 9998)).zfill(4)
        
        # Ensure the number doesn't end with repetitive patterns
        while last in ['1111', '2222', '3333', '4444', '5555', '6666', '7777', '8888']:
            last = str(random.randint(1, 9998)).zfill(4)
        
        generated_numbers.append(f"{countrycode}{Areacode}{second}{last}")
        
    
    return generated_numbers


# def randomnumbergen(AmountGen, countrycode):
#     NXX=['208','212','305','306','316','317',"481","512",'553','565','572']
#     NXX=['2137885900','2392877115','2077785651','7725329211','4026597509','7726348382','9293329473','8004321000','8508492751','6785248524','6166470520']
#     generated_numbers = []
#     for _ in range(AmountGen):
#         # second = str(random.randint(200, 999)).zfill(3)
#         second=random.choice(NXX)
#         # last = str(random.randint(1, 9998)).zfill(4)
        
#         # # Ensure the number doesn't end with repetitive patterns
#         # while last in ['1111', '2222', '3333', '4444', '5555', '6666', '7777', '8888']:
#         #     last = str(random.randint(1, 9998)).zfill(4)
        
#         generated_numbers.append(f"{countrycode}{second}")
    
#     return generated_numbers





    



# def validate_phone_numbers(phone_numbers):

#     validated_info = []

#     for number in phone_numbers:
#         try:
#             parsed_number = parse(number)
#             if not is_valid_number(parsed_number):
#                 continue

#             phone_carrier = carrier.name_for_number(parsed_number, "en") or "Unknown"
#             is_mobile = carrier._is_mobile(parsed_number) or "Unknown"
#             
#             country = region_code_for_number(parsed_number) or "unknown"

#             type_code = number_type(parsed_number)
#             if type_code == PhoneNumberType.MOBILE:
#                 line_type = "Mobile"
#             elif type_code == PhoneNumberType.FIXED_LINE:
#                 line_type = "Landline"
#             elif type_code == PhoneNumberType.FIXED_LINE_OR_MOBILE:
#                 line_type = "Mobile or Landline"
#             else:
#                 line_type = "Unknown"

#             validated_info.append({
#                 "number": number,
#                 "carrier": phone_carrier or "Unknown",
#                 "is_mobile": is_mobile,
#                 "region": region or "Unknown",
#                 "country": country or "Unknown"
#             })
#         except NumberParseException:
#             continue

#     return validated_info


NUMVERIFY_API_KEY= "6f02f18609cbe7069898391d6c86627d"


# def randomnumbergen(AmountGen, countrycode):
    
    
#     NXX=['2137885900','2392877115','2077785651','7725329211','4026597509','7726348382','9293329473','8004321000','8508492751','6785248524','6166470520']
#     generated_numbers = []
#     for _ in range(AmountGen):
        
#         second=random.choice(NXX)
        
#         generated_numbers.append(f"{countrycode}{second}")
    
#     return generated_numbers






def generator(request):
    form = numbersform()  # Your form to take user input
    
    if request.method == "POST":
        form = numbersform(request.POST)
        if form.is_valid():
            form.save()
            return redirect("generated")  # Redirect after form submission
    
    return render(request, "generatorpage.html", {"form": form})

def generated(request):
    # Get the latest entry from the database (last form submission)
    detailsgen = numb.objects.latest("id")
    
    AmountGen = detailsgen.inputnumb  # Get number of phone numbers to generate
    Areacode = detailsgen.Areacode  # Get the area code
    countrycode = detailsgen.countrycode  # Get the country code

    # Generate the numbers using the randomnumbergen function
    generated_numbers = randomnumbergen(AmountGen, Areacode,countrycode)
    
    
    
    context = {
        "AmountGen": AmountGen,
        "Areacode": Areacode,
        "countrycode": countrycode,
        "generated_numbers": generated_numbers  # Pass the list of generated numbers to the template
    }
    
    return render(request, "generated.html", context)



# using validator with api




  # (keep this secure in production!)

def numverify_lookup(phone_number):
    url = "http://apilayer.net/api/validate"

    params = {
        "access_key": NUMVERIFY_API_KEY,
        "number": phone_number,
        "country_code": "",
        "format": 1
    }

    try:
        response = requests.get(url, params=params)
        data = response.json()
        print(data)

        if not data.get("valid"):
            return None

        return {
            "number": data.get("international_format") or "Unknown",
            "carrier": data.get("carrier") or "Unknown",
            "country_name": data.get("country_name") or "Unknown",
            "line_type": data.get("line_type") or "Unknown",
            "location": data.get("location") or "Unknown",
            "country_code": data.get("country_code") or "Unknown",
            "valid": data.get("valid")
        }

    except Exception as e:
        return {"error": str(e)}
         








def validated_numbers_view(request):
    try:
        detailsgen = numb.objects.latest("id")
    except numb.DoesNotExist:
        return render(request, "validated.html", {"validated_numbers": [], "error": "No data found."})

    AmountGen = detailsgen.inputnumb
    Areacode = detailsgen.Areacode
    countrycode = detailsgen.countrycode

    generated_numbers =randomnumbergen(AmountGen,Areacode, countrycode)
    validated_data = []
    for phone_number in generated_numbers:
        info = numverify_lookup(phone_number)
        print(info)
        if info:
            validated_data.append(info)

    return render(request, "validated.html", {
        "validated_numbers": validated_data,
        "AmountGen": AmountGen,
        "Areacode": Areacode,
        "countrycode": countrycode
    })















# update you validator views to use tbis

# def validated_numbers_view(request):
#     try:
#         detailsgen = numb.objects.latest("id")
#     except numb.DoesNotExist:
#         return render(request, "validated.html", {"validated_numbers": [], "error": "No data found."})

#     AmountGen = detailsgen.inputnumb
#     Areacode = detailsgen.Areacode
#     countrycode = detailsgen.countrycode

#     # Step 1: Generate numbers
#     generated_numbers = randomnumbergen(AmountGen, Areacode, countrycode)

#     # Step 2: Filter valid numbers with known carriers
#     validated_data = filter_valid_known_carriers(generated_numbers)

#     return render(request, "validated.html", {
#         "validated_numbers": validated_data,
#         "AmountGen": AmountGen,
#         "Areacode": Areacode,
#         "countrycode": countrycode
#     })


# def validate_phone_numbers(phone_numbers):
#     validated_info = []

#     for number in phone_numbers:
#         try:
#             parsed_number = parse(number)

#             if not is_valid_number(parsed_number):
#                 continue

#             # Get carrier name (may return empty string)
#             phone_carrier = carrier.name_for_number(parsed_number, "en")
#             if not phone_carrier:
#                 phone_carrier = "Unknown"

#             # Get number type (landline/mobile)
#             type_code = number_type(parsed_number)
#             if type_code == PhoneNumberType.MOBILE:
#                 line_type = "Mobile"
#             elif type_code == PhoneNumberType.FIXED_LINE:
#                 line_type = "Landline"
#             elif type_code == PhoneNumberType.FIXED_LINE_OR_MOBILE:
#                 line_type = "Mobile or Landline"
#             else:
#                 line_type = "Unknown"

#             # Get region and country
#             
#             country = region_code_for_number(parsed_number) or "Unknown"

#             validated_info.append({
#                 "number": number,
#                 "carrier": phone_carrier,
#                 "line_type": line_type,
#                 "region": region,
#                 "country": country
#             })

#         except NumberParseException:
#             continue

#     return validated_info






