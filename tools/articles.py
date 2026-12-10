# Velacore Learn articles, batch 1. Written by vc-copy on 2026-11-13.
# Read by the Learn page template. Edit the text here, never in the built pages.
# Every source below was opened on 2026-11-13. Nothing here is published
# until vc-reviewer clears it and Dourado says so.

ARTICLES = [
    {
        "slug": "what-is-a-compounding-pharmacy",  # was what-is-a-503a-compounding-pharmacy until Nov 30 2026; netlify.toml forwards the old address
        "hero": ("lifestyle/pharmacy-lab", "A pharmacist in a clean room weighing powder on a balance"),
        "title": "What Is a Compounding Pharmacy?",
        "meta": "A compounding pharmacy prepares a medication to a prescription. The two federal categories, 503A and 503B, how they differ, and who regulates each.",
        "h1": "What is a compounding pharmacy?",
        "topic": "Pharmacy",
        "published": "2026-11-13",
        "reviewed": "2026-12-09",
        "answer": "A compounding pharmacy prepares a medication by combining, mixing or altering ingredients to a prescription. Federal law sets out two categories. A 503A compounding pharmacy is a state-licensed pharmacy that prepares a medication for one named patient after it receives a valid prescription for that patient. A 503B outsourcing facility registers with the FDA and follows manufacturing rules. The two are named after sections 503A and 503B of the Federal Food, Drug, and Cosmetic Act.",
        "sections": [
            ("What 503A means", [
                "The FDA describes compounding as a practice in which a licensed pharmacist or a licensed physician combines, mixes or alters ingredients of a drug to create a medication tailored to the needs of an individual patient.",
                "Section 503A of the Federal Food, Drug, and Cosmetic Act sets the conditions under which a compounded drug can be made without going through the FDA approval process. Under 503A, the compounding is done by a licensed pharmacist in a state-licensed pharmacy or a federal facility, or by a licensed physician.",
                "A drug made under 503A is exempt from three federal requirements: FDA approval before marketing, current good manufacturing practice rules, and labeling with adequate directions for use. Those exemptions apply only when the conditions of the section are met.",
            ]),
            ("What patient-specific prescription means", [
                "The central condition of 503A is the prescription. The FDA states that drugs under this section must be compounded based on the receipt of valid patient-specific prescriptions.",
                "In plain terms, the pharmacy prepares the medication for one named person, after a licensed prescriber has written a prescription for that person. A 503A pharmacy does not make a batch for general sale and then look for buyers.",
                           ]),
            ("Why a prescriber might choose a compounded medication", [
                "The FDA says a drug may be compounded for a patient who cannot be treated with an FDA-approved medication. It gives two examples. One is a patient with a dye allergy. The other is a child or an elderly patient who cannot swallow a tablet or capsule.",
                "That is the idea behind the FDA's description of compounding: a medication tailored to the needs of an individual patient.",
                "Whether a compounded medication is appropriate is a clinical decision. The prescriber makes it for the individual patient. The pharmacy does not.",
                "The FDA also says compounded drugs can serve an important medical need for certain patients, and that they may also pose risks. It adds that compounded drugs should only be used in patients whose medical needs cannot be met by an FDA-approved drug. Compounded medications are not FDA approved, which the FDA says means it does not review their safety, effectiveness or quality before they are marketed.",
            ]),
            ("What the FDA says about the ingredients a 503A pharmacy may use", [
                "Section 503A sets conditions on the ingredients as well as on the prescription. A bulk drug substance is an active ingredient used in compounding. The FDA's page on bulk drug substances under section 503A says a state-licensed pharmacist or physician may only compound drug products using bulk drug substances that meet one of three conditions.",
                "- If an applicable monograph exists in the United States Pharmacopeia or the National Formulary, it complies with the monograph and with the USP chapter on pharmacy compounding.\n"
                "- It is a component of an FDA-approved drug product, if no applicable monograph exists.\n"
                "- It appears on the FDA's list of bulk drug substances that can be used in compounding, if no monograph exists and the substance is not a component of an approved drug.",
                "Each bulk drug substance must also have a valid certificate of analysis and be manufactured by an establishment registered with the FDA under section 510.",
                "The FDA is still developing that list. It has asked for nominations, and it consults the Pharmacy Compounding Advisory Committee and the U.S. Pharmacopeia Convention as it evaluates them.",
                "This article names no ingredient. The FDA's own page is the place to check the current rules and the list.",
            ]),
            ("What a 503B outsourcing facility is", [
                "Section 503B was added in 2013 by the Drug Quality and Security Act. It created a voluntary category of compounder called an outsourcing facility.",
                "The law defines an outsourcing facility as a facility at one geographic location or address that is engaged in the compounding of sterile drugs and has chosen to register with the FDA.",
                "An outsourcing facility may distribute compounded drugs under a patient-specific prescription. It may also fill an order from a health care provider, such as a hospital, that is not for an identified individual patient. That second route is often called office stock.",
            ]),
            ("What a 503B outsourcing facility must meet", [
                "A compounder chooses to become an outsourcing facility. Once it registers with the FDA, it must comply with the requirements of section 503B.",
                "Drugs made in an outsourcing facility must meet current good manufacturing practice requirements, often shortened to CGMP. The FDA describes outsourcing facilities as subject to increased quality standards, and it inspects them according to a risk-based schedule.",
                "An outsourcing facility also reports adverse events to the FDA. It gives the FDA a list of the drugs it compounded during the previous six months, once when it first registers and again each June and December.",
                "Its drugs can qualify for exemptions from FDA approval requirements and from the requirement to label products with adequate directions for use. They cannot be exempt from CGMP.",
                "In every setting, other federal law still applies, including the rules about insanitary conditions.",
            ]),
            ("How 503A and 503B differ", [
                "- <strong>Prescription.</strong> 503A requires a valid prescription for an individual patient. 503B can also supply health care providers without one.\n"
                "- <strong>Manufacturing rules.</strong> 503A pharmacies are exempt from current good manufacturing practice requirements. 503B outsourcing facilities must comply with them.\n"
                "- <strong>Registration.</strong> 503A pharmacies are licensed by their state. 503B facilities register with the FDA.\n"
                "- <strong>Reporting.</strong> 503B facilities report adverse events to the FDA and send it a list of the drugs they compounded every six months.",
                "One thing is the same for both. Compounded medications are not FDA approved and are not reviewed by the FDA for safety or efficacy. That is true whether the drug comes from a 503A pharmacy or a 503B outsourcing facility.",
            ]),
            ("Who regulates each", [
                "State boards of pharmacy have primary responsibility for the day-to-day oversight of state-licensed pharmacies, which includes 503A pharmacies. The FDA also carries out surveillance and for-cause inspections of these pharmacies.",
                "Outsourcing facilities registered under 503B are overseen primarily by the FDA, which inspects them on a risk-based schedule.",
                "So the short answer to who regulates a 503A pharmacy is the state first, with the FDA in a supporting role. For a 503B outsourcing facility, it is the FDA first.",
            ]),
            ("Where the pharmacy fits at Velacore", [
                "Velacore Health is a telehealth platform. Velacore coordinates access and education, the independent licensed clinician makes the prescribing decision, and a licensed compounding pharmacy fills the prescription.",
                "Every program is prescription only. You complete an online intake, a clinician licensed in your state reviews it, and medication is prepared only if that clinician prescribes. If the clinician decides, for a medical reason, not to prescribe, nothing is ordered and your program payment is refunded in full.",
                'The steps are set out on the <a href="../how-it-works.html">how it works page</a>.',
            ]),
        ],
        "faq": [
            ("Is a 503A pharmacy regulated by the FDA?", "Mostly by its state. State boards of pharmacy have primary responsibility for day-to-day oversight, and the FDA carries out surveillance and for-cause inspections."),
            ("Does a 503A pharmacy need a prescription for each patient?", "Yes. Drugs under section 503A must be compounded based on a valid patient-specific prescription."),
            ("Are medications from a 503B facility FDA approved?", "No. The FDA states that compounded drugs are not FDA approved, and that covers both categories."),
            ("Why would a prescriber choose a compounded medication?", "The FDA says a drug may be compounded for a patient who cannot be treated with an FDA-approved medication, for example a patient with a dye allergy. The FDA also says compounded drugs should only be used in patients whose medical needs cannot be met by an FDA-approved drug. The prescriber makes that clinical decision for the individual patient."),
            ("What ingredients can a 503A pharmacy use?", "The FDA says a 503A pharmacy may only compound using bulk drug substances that meet one of three conditions. If an applicable monograph exists, the substance complies with it and with the USP chapter on pharmacy compounding. If no monograph exists, it is a component of an FDA-approved drug product. If no monograph exists and it is not a component of an approved drug, it appears on the FDA's list of bulk drug substances that can be used in compounding. Each substance also needs a valid certificate of analysis and must be made by an establishment registered with the FDA."),
            ("Is a compounded drug the same as a generic drug?", "No. The FDA approves generic drugs, and compounded drugs are not FDA approved."),
            ("How often does the FDA inspect a 503B outsourcing facility?", "The FDA inspects outsourcing facilities according to a risk-based schedule. It also says they are subject to increased quality standards."),
            ("Who fills Velacore prescriptions?", "Prescriptions written by the independent clinicians are filled by licensed compounding pharmacies. Every program is prescription only."),
        ],
        "program": None,
        "sources": [
            ("FDA, Human Drug Compounding", "https://www.fda.gov/drugs/guidance-compliance-regulatory-information/human-drug-compounding"),
            ("FDA, Human Drug Compounding Laws", "https://www.fda.gov/drugs/human-drug-compounding/human-drug-compounding-laws"),
            ("FDA, Compounding and the FDA: Questions and Answers", "https://www.fda.gov/drugs/human-drug-compounding/compounding-and-fda-questions-and-answers"),
            ("FDA, Information for Outsourcing Facilities", "https://www.fda.gov/drugs/human-drug-compounding/information-outsourcing-facilities"),
            ("FDA, Bulk Drug Substances Used in Compounding Under Section 503A", "https://www.fda.gov/drugs/human-drug-compounding/bulk-drug-substances-used-compounding-under-section-503a-fdc-act"),
        ],
    },
    {
        "slug": "semaglutide-vs-tirzepatide",
        "hero": ("products/learn-sema-tirz", "Illustration: Semaglutide and Tirzepatide vials side by side"),
        "title": "Semaglutide vs Tirzepatide Explained",
        "meta": "Semaglutide acts on the GLP-1 receptor. Tirzepatide acts on the GIP and GLP-1 receptors. A plain look at the mechanisms. Prescription required.",
        "h1": "Semaglutide and tirzepatide: how the two differ",
        "topic": "GLP-1",
        "published": "2026-11-13",
        "reviewed": "2026-11-20",
        "answer": "Semaglutide is a GLP-1 receptor agonist, which means it acts on one hormone receptor. Tirzepatide is a dual GIP and GLP-1 receptor agonist, which means it acts on two. Both are prescription only, and a licensed clinician decides whether either one is appropriate.",
        "sections": [
            ("What GLP-1 and GIP are", [
                "GLP-1 stands for glucagon-like peptide-1. GIP stands for glucose-dependent insulinotropic polypeptide. Both are hormones made in the intestine.",
                "A receptor agonist is a medication that activates a hormone's receptor. The National Institute of Diabetes and Digestive and Kidney Diseases puts it in plainer words: the medication mimics the hormone.",
                "Both receptors are part of pathways involved in blood sugar regulation and appetite signaling. This article describes what each medication acts on. It does not describe what either one will do for a particular person.",
            ]),
            ("How semaglutide works", [
                "Semaglutide is a peptide that acts on the GLP-1 receptor. It mimics one hormone, GLP-1. That single target is why it is called a GLP-1 receptor agonist.",
                "The FDA lists semaglutide among the GLP-1 receptor agonist medications.",
                'In the <a href="../programs/semaglutide.html">Semaglutide program</a>, it is prepared as an injection given under the skin, with five dose levels, or as an oral form taken daily. The clinician sets your starting level and reviews an update from you each month before any increase.',
            ]),
            ("How tirzepatide works", [
                "Tirzepatide is a peptide that acts on two receptors, GIP and GLP-1. It mimics two hormones instead of one. That is why it is called a dual GIP and GLP-1 receptor agonist.",
                'In the <a href="../programs/tirzepatide.html">Tirzepatide program</a>, it is also prepared as an injection given under the skin. It has five dose levels as well, with the same monthly review before any increase.',
                "So the difference is the number of receptors. Semaglutide acts on one, the GLP-1 receptor. Tirzepatide acts on two, the GIP receptor and the GLP-1 receptor. They are two different medications, and each needs its own prescription.",
            ]),
            ("What the two have in common", [
                "- Both are peptides.\n"
                "- Both act on the GLP-1 receptor.\n"
                "- In our programs both come as an injection under the skin, and Semaglutide also has an oral form. The clinician writes the schedule on your prescription.\n"
                "- Both are prescription only.\n"
                "- In our programs, the program price for both includes shipping, clinician reviews and baseline labs at a national laboratory when the clinician orders them.",
                "The compounded versions in our programs are prepared by a licensed compounding pharmacy to your clinician's prescription. Compounded medications are not FDA approved and are not reviewed by the FDA for safety or efficacy.",
            ]),
            ("What this article does not compare", [
                "This article covers mechanism only. It does not say which medication is better, and it does not compare how people respond to them. Acting on two receptors is a description of how a medication works. It is not a statement that one is stronger or more suitable than the other.",
                "Which medication fits a person is a clinical question. It depends on health history, current medications and other things only a clinician can weigh.",
                "Knowing the mechanism is useful background for a conversation with a clinician. It is not a way to choose a medication on your own.",
            ]),
            ("The clinician decides which one, if either", [
                "The licensed clinician makes the prescribing decision. You choose the program you want to start with and complete an online intake about your health, history and medications. A clinician licensed in your state reviews it and decides which program, if any, is appropriate.",
                "Both programs are for adults 18 to 74 with a body mass index of 27 or above, or 25 or above with a related health condition. A video visit is available on request through patient support, and it is required for the first prescription in a few states.",
                "For both programs, the clinician reviews your progress each month until your dose is steady, then quarterly. Refills ship every four weeks.",
                "If the clinician decides, for a medical reason, not to prescribe, nothing is ordered and your program payment is refunded in full. Velacore coordinates access and education. It does not prescribe.",
            ]),
        ],
        "faq": [
            ("Is tirzepatide a GLP-1?", "It acts on the GLP-1 receptor and also on the GIP receptor. That is why it is described as a dual GIP and GLP-1 receptor agonist."),
            ("Are both given as injections?", "Tirzepatide is, as an injection given under the skin. Semaglutide comes as an injection or as an oral form taken daily. The clinician decides the form."),
            ("Which one is better?", "We do not make that comparison. The licensed clinician decides which program, if any, is appropriate for you."),
            ("Do I need a prescription for either one?", "Yes. Both are prescription only."),
        ],
        "program": None,
        "sources": [
            ("National Institute of Diabetes and Digestive and Kidney Diseases, Prescription Medications to Treat Overweight & Obesity", "https://www.niddk.nih.gov/health-information/weight-management/prescription-medications-treat-overweight-obesity"),
            ("FDA, FDA's Concerns with Unapproved GLP-1 Drugs Used for Weight Loss", "https://www.fda.gov/drugs/drug-alerts-and-statements/fdas-concerns-unapproved-glp-1-drugs-used-weight-loss"),
        ],
    },
    {
        "slug": "what-is-microdosing-glp-1",
        "hero": ("products/learn-microdosing", "Illustration: Microdosing GLP-1 vial and oral dropper"),
        "title": "What Is Microdosing GLP-1?",
        "meta": "Microdosing GLP-1 means a lower dose than standard programs. It is not an FDA-defined term. What it means and how our program describes it.",
        "h1": "What is microdosing GLP-1?",
        "topic": "GLP-1",
        "published": "2026-11-13",
        "reviewed": "2026-11-20",
        "answer": "Microdosing GLP-1 means taking a GLP-1 medication at a lower dose than standard programs use. The word is informal and is not a term the FDA defines. In our program it describes a low dose of a GLP-1 medication combined with other ingredients, prescribed only when a licensed clinician decides it is appropriate.",
        "sections": [
            ("What the term means", [
                "GLP-1 medications are receptor agonists, which means they act on the receptor for a hormone called glucagon-like peptide-1. Our standard programs use five dose levels and move through them with clinician review.",
                "Microdosing is the name some programs give to a dose that sits below those standard levels. The word describes the size of the dose relative to a standard program. It does not describe a specific amount.",
                "People search for it in two ways: what a microdose of a GLP-1 is, and how it compares with a regular dose. This article takes both in order.",
            ]),
            ("Microdosing is not an FDA-defined term", [
                "Microdosing is not a term the FDA defines. It is a word used by clinics and telehealth programs. The FDA's own page on compounded GLP-1 medications, listed in the sources below, does not use it.",
                "Because there is no official definition, the word can mean different things from one program to the next. The useful questions are plain ones: which medication, in what form, prepared by which kind of pharmacy, and who sets the dose.",
                "Our microdosing program uses compounded medication. Compounded medications are not FDA approved and are not reviewed by the FDA for safety or efficacy.",
                "The FDA also encourages patients using compounded semaglutide or tirzepatide to talk with their health care provider or compounder about how to measure and administer the intended dose.",
            ]),
            ("How our program describes it", [
                'The <a href="../programs/microdosing.html">Microdosing GLP-1 program</a> uses a GLP-1 medication at a lower dose than the standard weight programs. It is combined in one preparation with ingredients such as NAD+, B12, L-carnitine, inositol, methionine, choline, magnesium or L-theanine.',
                "There are seven formulations, in oral or injectable form. Your clinician picks the one that fits your intake. Each preparation is compounded by a licensed pharmacy to your clinician's prescription, and ingredient availability can vary by state and pharmacy.",
            ]),
            ("How a microdose program differs from a standard dose program", [
                "On our site, the differences are these.",
                "- The GLP-1 dose is lower.\n"
                "- The GLP-1 is combined with other ingredients in one preparation.\n"
                "- There are oral options as well as injections.\n"
                "- The clinician reviews on a 12-week cycle rather than monthly.\n"
                "- Eligibility is different. The microdosing program is for adults 18 to 74 with a body mass index over 20. The standard GLP-1 programs are for adults 18 to 74 with a body mass index of 27 or above, or 25 or above with a related health condition.",
                "The clinician decides which program fits your intake.",
            ]),
            ("Who sets the dose", [
                "The licensed clinician makes the prescribing decision, and that includes the dose. We do not publish dose figures for this program, and this article is not a dosing guide.",
                "The process runs in the same order as every Velacore program. You complete an online intake about your health, history and goals. A licensed clinician in your state reviews it, usually without a live appointment. If appropriate, the clinician chooses the formulation and form and prescribes a 4-week supply.",
                "Every 12 weeks you update a short intake and the clinician reviews it. You can ask patient support for a video visit at any time. Refills ship every 4 weeks. The price and what it includes are set out on the program page.",
            ]),
            ("What we do not say about microdosing", [
                "You will find many claims online about what a low dose of a GLP-1 medication does. We do not make them. This article describes what the term means and what is in our program. It makes no statement about what the program does for any condition.",
                "Whether a low dose, a standard dose or no GLP-1 medication at all is appropriate for you is a question for a licensed clinician. If the clinician decides, for a medical reason, not to prescribe, nothing is ordered and your program payment is refunded in full.",
            ]),
        ],
        "faq": [
            ("Is microdosing GLP-1 FDA approved?", "No. The program uses compounded medication, and compounded medications are not FDA approved. Microdosing is also not a term the FDA defines."),
            ("Is a microdose taken by mouth or by injection?", "Either. There are seven formulations in oral or injectable form, and your clinician picks the one that fits your intake."),
            ("How much lower is the dose?", "The clinician sets the dose on your prescription. We do not publish dose figures."),
            ("Do I need a prescription?", "Yes. The program is prescription only, and the licensed clinician decides whether it is appropriate for you."),
        ],
        "program": "microdosing",
        "sources": [
            ("FDA, FDA's Concerns with Unapproved GLP-1 Drugs Used for Weight Loss", "https://www.fda.gov/drugs/drug-alerts-and-statements/fdas-concerns-unapproved-glp-1-drugs-used-weight-loss"),
            ("FDA, Human Drug Compounding", "https://www.fda.gov/drugs/guidance-compliance-regulatory-information/human-drug-compounding"),
            ("FDA, Compounding and the FDA: Questions and Answers", "https://www.fda.gov/drugs/human-drug-compounding/compounding-and-fda-questions-and-answers"),
        ],
    },
    {
        "slug": "how-to-get-a-glp-1-prescription-online",
        "hero": ("lifestyle/learn-glp1-online", "Hands holding a phone over a kitchen table"),
        "title": "How to Get a GLP-1 Prescription Online",
        "meta": "The steps: an online intake, review by a licensed clinician, a video visit in some states, then a pharmacy fills. A prescription is not guaranteed.",
        "h1": "How getting a GLP-1 prescription online works",
        "topic": "Telehealth",
        "published": "2026-11-13",
        "reviewed": "2026-11-20",
        "answer": "You complete an online intake, a licensed clinician reviews it and decides whether to prescribe, and if they do, a pharmacy prepares the medication and ships it to you. In a few states the first prescription requires a live video visit. A prescription is not guaranteed.",
        "sections": [
            ("It starts with an online intake", [
                "Getting a GLP-1 prescription online follows the same order as getting one in person. A clinician reviews you first, and a pharmacy fills second. The difference is that the review happens through telehealth.",
                "You pick a program and complete a secure online intake about your goals, health history and medications. The intake runs on our telehealth services partner's pages, not on this website.",
                'Velacore lists three GLP-1 programs: <a href="../programs/semaglutide.html">Semaglutide</a>, <a href="../programs/tirzepatide.html">Tirzepatide</a> and <a href="../programs/microdosing.html">Microdosing GLP-1</a>. Every one is prescription only.',
                "The semaglutide and tirzepatide programs are for adults 18 to 74 with a body mass index of 27 or above, or 25 or above with a related health condition. The microdosing program is for adults 18 to 74 with a body mass index over 20.",
            ]),
            ("A licensed clinician reviews it and decides", [
                "A physician or nurse practitioner licensed in your state reviews your intake. The licensed clinician makes the prescribing decision, based solely on clinical judgment. Velacore coordinates access and education and has no say in that decision.",
                "The clinicians are independent providers, engaged through our telehealth services partner. They are credentialed, background checked and covered by malpractice insurance before they review intakes. Clinician hours are 7am to 7pm Central Time, Monday to Friday, not including holidays.",
                "A prescription is not guaranteed. Prescriptions are issued only when clinically appropriate. If the clinician decides, for a medical reason, not to prescribe, nothing is ordered and your program payment is refunded in full.",
            ]),
            ("When a video visit is required", [
                "People often search for a GLP-1 online with no video visit. At Velacore, that depends on the state you live in.",
                "Most reviews happen without a live appointment. A video visit is required for the first prescription in Arkansas, the District of Columbia, Delaware, Kansas, Mississippi, New Mexico, Rhode Island and West Virginia.",
                "Everywhere else, a video visit is optional. You can ask patient support for one at any time.",
            ]),
            ("A pharmacy fills the prescription", [
                "If the clinician prescribes, a licensed compounding pharmacy prepares your medication and ships it to your door. Shipping is included, and ongoing plans ship every four weeks.",
                "Compounded medications are not FDA approved and are not reviewed by the FDA for safety or efficacy.",
                "Labs are not required before your first prescription. The clinician orders them only if they decide labs are needed. For the semaglutide and tirzepatide programs, baseline labs the clinician orders are done through a national laboratory at no cost to you, and the clinician reviews the results at your next check-in.",
                "After that, the clinician reviews your progress each month until your dose is steady, then quarterly.",
            ]),
            ("Paying without insurance", [
                "Programs are paid out of pocket and are not billed to insurance. The price you see is the whole program price. The one exception is an optional medication a clinician may prescribe for pickup at a local pharmacy, which you pay for there. There is no separate consultation or physician fee, and shipping is included.",
                "Accepted payment methods are Visa, Mastercard, FSA and HSA cards, Apple Pay and Google Pay. American Express is not accepted.",
                'You can cancel at any time for any reason. Cancel at least 72 hours before your next billing date, or that charge still goes through. Payments already made are not refunded when you cancel. The full terms are in the <a href="../refund-policy.html">refund policy</a>.',
            ]),
            ("What telehealth cannot do", [
                "- It cannot promise a prescription. Starting a visit is not a guarantee of treatment.\n"
                "- It cannot handle an emergency. If you are experiencing a medical emergency, call 911 or go to the nearest emergency room.\n"
                "- It cannot skip the prescription. The FDA lists a website that does not require a prescription as a warning sign of an unsafe online pharmacy.\n"
                "- It cannot take a medication back. Medications are non-returnable once dispensed, as required by federal and state pharmacy law.",
                "The FDA also advises patients to get a prescription from their doctor and fill it at a state-licensed pharmacy.",
                "Patient support is available 24 hours a day, every day, and you can message patient support or ask for a video visit through your patient portal.",
            ]),
        ],
        "faq": [
            ("Can I get a GLP-1 prescription online without a video visit?", "In most states, yes. Most reviews happen without a live appointment. A video visit is required for the first prescription in Arkansas, the District of Columbia, Delaware, Kansas, Mississippi, New Mexico, Rhode Island and West Virginia."),
            ("Can I get a GLP-1 online without insurance?", "Insurance is not needed. Programs are paid out of pocket and are not billed to insurance."),
            ("Will I definitely get a prescription?", "No. A prescription is not guaranteed. If the clinician decides, for a medical reason, not to prescribe, nothing is ordered and your program payment is refunded in full."),
            ("Which states are covered?", "All 50 US states and the District of Columbia. Every prescription requires review by a clinician licensed for your state."),
        ],
        "program": None,
        "sources": [
            ("FDA, Considering an Online Pharmacy?", "https://www.fda.gov/drugs/besaferx-your-source-online-pharmacy-information/considering-online-pharmacy"),
            ("FDA, FDA's Concerns with Unapproved GLP-1 Drugs Used for Weight Loss", "https://www.fda.gov/drugs/drug-alerts-and-statements/fdas-concerns-unapproved-glp-1-drugs-used-weight-loss"),
        ],
    },
]
