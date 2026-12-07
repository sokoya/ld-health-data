1. NHS Data Model and Dictionary

The NHS Data Model and Dictionary provides a reference point for approved information standards notices to support Health care activities within the NHS. It is maintained and published by digital.nhs.uk

The admission method is well explained on the NHS Data Model and Dictionary website. Admission method is the method of admission to a Hospital Provider Spell ( Is the total continous stay of a PATIENT using a Hospital bed on premises controlled by a Health Care Provider during which medical care is the responsibility of one or more CONSULTANTS, or the PATIENT is receiving care under one or more Nursing episodes or widwife Episodes ina WARD).

Some of the Admission Methods are:

Code    Description
11      Waiting List
12      Booked
13      Planned
21      Emergency: Emergency Care Department or dental casualty department of the provider

        Note: an Emergency Care Department (ECD) is one of three types:
        1. Major ECD: consultant-led, open 24/7
        2. Single-specialty ECD: e.g. eye casualty
        3. Urgent Treatment Centre: open at least 12 hours a day, bookable via NHS 111
22      Request for immediate admission
23      Emergency admission - Bed Bureau
24      Consultant Clinic

More codes can be found here - https://www.datadictionary.nhs.uk/attributes/admission_method.html

2. Hospital Episode Statistics (HES)
This is a curated data product containing details about admissions, outpatient appointments and historical accident and emergency attendances at NHS hospitals in England.

HES provides data for the purpose of healthcare analysis to the NHS, government and others including:

- national bodies and regulators, such as the Department of Health, NHS England, Public Health England, NHS Improvement and the CQC
- Integrated Care Boards (ICBs) 
- provider organisations
- government departments
- researchers and commercial healthcare bodies
- National Institute for Clinical Excellence (NICE)
- patients, service users and carers
- the media

Through the increasing multiple use of HES the ongoing benefits provided by such a clearly defined data product is clear.

HES can be used for:
- monitoring trends and patterns in NHS hospital activity
- assessing effective delivery of care 
- supporting local service planning
- providing the basis for national indicators of clinical quality
- revealing health trends over time
- informing patient choice
- determining fair access to health care
- developing, monitoring and evaluating government policy
- supporting NHS and parliamentary accountability
- national policy making
- benchmarking performance against other hospital providers or ICBs 
- academic research
- analysing service usage and planning change
- providing advice to ministers and answering a wide range of parliamentary questions
- national and local press articles
- international comparison

The Emergency Care Data Set (ECDS) is the national data set for urgent and emergency care, following a phased transition in reporting to the ECDS that commenced in October 2017. It replaced the HES Accident and Emergency Commissioning Data Set in April 2020.

HES does not include all mental health specific hospital activity, as Mental Health providers are required to submit this activity to the Mental Health Services Data Set (MHSDS https://digital.nhs.uk/data-and-information/data-collections-and-data-sets/data-sets/mental-health-services-data-set).

Take out from HES: an episode is a continuous period of care under one consultant at a single hospital, while a spell is the full continuous stay at a single hospital from admission to discharge or death.


3. Delen classifications browser

The NHS Classifications Browser allows you to browse and search the ICD-10 and OPCS-4 statistical classifications and contains links to the current NHS England National Clinical Coding Standards. It is updated with each release of the ICD-10 or OPCS-4 classifications or the National Clinical Coding Standards.

The UK OPCS Classification of intervention and procedures (OPCS-4) is an NHS  approved and mandated information standard published under section 250 of the Health and Social Care Act 2012. OPCS-4 is updated every 3 years with formal notificationof an update issued through an information Standard notice including publication of key supporting documents such as a summary of core changes for a given release. The updated version is 4.11

ICD-10
This is the World Health Organization classification of diagnoses. Hospitals use it to code why a patient is treated.

This project code F70-F79
F70 - Mild mental retardation
F71 - Moderate mental retardation
F72 - Severe mental retardation
F73 - Profound mental retardation
F78 - Other mental retardation
F79 - Unspecified Mental retardation


Differences and Comparsim between SNOMED vs ICD-10/OPCS
SNOMED is a detailed clinical terminology for recording patient care at the point of entry, whereas ICD-10 (diagnoses) and OPCS- (Procedures) and statistical classifications used in the UK for hospital reporting, funding and national statistics

Features            SNOMED UK                                   ICD-10                                      OPCS-4

Primary Job         Direct patient care, EHR Notes, clinical    Diagnosis classification for                Procedure and            
                    decision support                            statistics,epidemology and reporting        intervention classification
                                                                                                            for hospital activity and funding

Who Enters It       Clinicians at the point of care             Clinical coders, ususally post-discharge    Clinical orders usually
                                                                notes                                       discharge from notes

Granularity         Very fine-grained; covers symptoms,         Coarser, mutually exclusive buckets         Structured procedures  
                    findings, diagnoses, procedures and more    grouped into chapters                       categories - current version
                                                                                                            OPCS4.10
                                                                                                
Code Format         Numeric concepts (eg. 85189001 = acute      Alphanumeric (eg K351 = acute appendictis)  Alphanumeric (eg HO1 =
                    appendictis)                                                                            emergency excision of appendix)

Update Cadence      Updated frequently (typically twice a year) Updated periodically: ICD-11 is the newer   Updated every three years

