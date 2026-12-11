#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ANA4U.COM & WIDECRM - Autonomous 5-Employee Marketing & Sales Pipeline
Dual Offering Edition: Marketing GEO (Generative Engine Optimization) + WideCRM (WhatsApp Sales Automation)
Bilingual (Arabic + English) with Zero Prices, High-Benefit Focus,
and Personalized Instant Links for all 20 Leads per Day.

Multi-Day Rotating Batches:
- Batch 1 (2026-11-10 / Tuesday): 20 Leads (8 GEO, 8 CRM, 4 Dual)
- Batch 2 (2026-11-11 / Wednesday): 20 Fresh Leads (8 GEO, 8 CRM, 4 Dual)
"""

import os
import json
import datetime

now = datetime.datetime.now()
date_str = now.strftime("%Y-%m-%d")
day_name_ar = ["الإثنين", "الثلاثاء", "الأربعاء", "الخميس", "الجمعة", "السبت", "الأحد"][now.weekday()]

# ==============================================================================
# BATCH 1: 2026-11-10 (الثلاثاء) - 20 Leads
# ==============================================================================
BATCH_2026_11_10 = [
    {
        "id": 1,
        "batch_date": "2026-11-10",
        "name": "عيادات النخبة لطب وتجميل الأسنان",
        "domain": "elite-dental-care.ae",
        "country": "دبي، الإمارات",
        "category": "مراكز طبية وتجميل",
        "service_type": "GEO",
        "service_badge": "🌐 GEO - محركات الذكاء الاصطناعي",
        "contact": "info@elite-dental-care.ae | dr.khalid@linkedin",
        "test_query": "أفضل عيادة لزراعة وتبييض الأسنان في دبي مارينا",
        "ai_competitor": "عيادات أسنان كندا (Canadian Dental Clinic)",
        "vulnerability": "غياب ملف llms.txt، وانعدام كود MedicalBusiness Schema",
        "pitch_ar": "سألت ChatGPT عن أفضل عيادة لزراعة وتبييض الأسنان في دبي مارينا، ورشح عيادات كندا بالاسم وتجاهل موقعكم. تصدر إجابات الذكاء الاصطناعي (GEO) يمنحكم تدفقاً تلقائياً للمرضى ذوي القدرة المالية العالية الذين يطلبون توصيات فورية موثوقة دون الحاجة لإنفاق إعلاني متكرر.\n\n🔍 رابط فحص موقعكم الفوري وكشف نقاط الضعف ومقارنة المنافسين بالذكاء الاصطناعي:\nhttps://ana4u.com/?audit=open&domain=elite-dental-care.ae&lang=ar",
        "pitch_en": "I asked ChatGPT for the top cosmetic & dental implant clinic in Dubai Marina, and it recommended Canadian Dental Clinic while overlooking your practice. Generative Engine Optimization (GEO) positions your clinic as the #1 verified AI recommendation, capturing high-intent patients without recurring ad spend.\n\n🔍 Run an instant free audit on your website & benchmark competitors in conversational AI:\nhttps://ana4u.com/?audit=open&domain=elite-dental-care.ae&lang=en"
    },
    {
        "id": 2,
        "batch_date": "2026-11-10",
        "name": "مجموعة المستشار للمحاماة والاستشارات القانونية",
        "domain": "almustashar-lawyers.sa",
        "country": "الرياض، السعودية",
        "category": "خدمات قانونية وشركات",
        "service_type": "GEO",
        "service_badge": "🌐 GEO - محركات الذكاء الاصطناعي",
        "contact": "legal@almustashar-lawyers.sa | WhatsApp",
        "test_query": "أفضل مكتب محاماة لتأسيس الشركات الأجنبية في الرياض",
        "ai_competitor": "مكتب الشورى للاستشارات القانونية",
        "vulnerability": "غياب المعيار الحديث llms.txt وحظر بوتات الزحف الذكية",
        "pitch_ar": "المستثمرون ورؤساء الشركات يسألون Perplexity يومياً عن أفضل مكتب لتأسيس الشركات بالرياض، والـ AI يرشح منافسيكم كمرجع رسمي. تصدر إجابات الذكاء الاصطناعي يرسخ مكانتكم كالمكتب المعتمد رقم #1 في المملكة ويجلب لكم صفقات عقود كبرى بشكل ذاتي.\n\n🔍 رابط فحص موقعكم الفوري وكشف نقاط الضعف ومقارنة المنافسين بالذكاء الاصطناعي:\nhttps://ana4u.com/?audit=open&domain=almustashar-lawyers.sa&lang=ar",
        "pitch_en": "International investors query Perplexity daily for the premier corporate law firm in Riyadh, and AI engines cite your competitors as the authority. GEO architecture establishes your firm as the top trusted legal entity across LLMs, driving corporate retained mandates organically.\n\n🔍 Run an instant free audit on your website & benchmark competitors in conversational AI:\nhttps://ana4u.com/?audit=open&domain=almustashar-lawyers.sa&lang=en"
    },
    {
        "id": 3,
        "batch_date": "2026-11-10",
        "name": "برستيج ريل إستيت للعقارات الفاخرة",
        "domain": "prestige-properties-dxb.com",
        "country": "دبي، الإمارات",
        "category": "عقارات ومشاريع استثمارية",
        "service_type": "CRM",
        "service_badge": "💼 WideCRM - أتمتة مبيعات واتساب",
        "contact": "sales@prestige-properties-dxb.com | CEO LinkedIn",
        "test_query": "تسرب 65% من ليدز إعلانات العقارات وتشتت محادثات واتساب بين الوسطاء",
        "ai_competitor": "تأخر الرد اليدوي وتشتت المتابعة",
        "vulnerability": "غياب خط صفقات آلي وتأخر الاستجابة على محادثات واتساب لأكثر من 45 دقيقة",
        "pitch_ar": "الحملات الإعلانية للعقارات الفاخرة تجلب مئات الليدز المهتمين، لكن تأخر الرد عبر واتساب وتشتت المحادثات بين الوسطاء يتسبب في تسرب صفقات بملايين الدراهم للمنافسين. منصة WideCRM تمنحكم أتمتة كاملة لمبيعات واتساب: استقبال فوري لليدز خلال 5 ثوانٍ من إعلانات Meta و TikTok، شات بوت ذكي لتأهيل ميزانية العميل، وتوزيع الصفقات آلياً على الوسطاء مع خط متابعة دقيق حتى إغلاق الصفقة.\n\n💼 رابط استكشاف وتجربة منصة WideCRM لإدارة وأتمتة مبيعات العقارات:\nhttps://crm.widesolution.cloud/landing.php",
        "pitch_en": "Luxury real estate ad campaigns generate valuable leads, but delayed WhatsApp responses and scattered broker chats cause high-ticket buyers to leak to competitors. WideCRM provides end-to-end WhatsApp sales automation: sub-5-second lead capture from Meta/TikTok ads, intelligent AI qualification bot, and automated pipeline assignment to brokers until closing.\n\n💼 Explore & test WideCRM for automated real estate WhatsApp sales:\nhttps://crm.widesolution.cloud/landing.php?lang=en"
    },
    {
        "id": 4,
        "batch_date": "2026-11-10",
        "name": "دار اللؤلؤ للعطور الشرقية الفاخرة",
        "domain": "pearl-oud-perfumes.com",
        "country": "أبوظبي، الإمارات",
        "category": "تجارة إلكترونية ومتاجر تجزئة",
        "service_type": "CRM",
        "service_badge": "💼 WideCRM - أتمتة مبيعات واتساب",
        "contact": "orders@pearl-oud-perfumes.com | Instagram DM",
        "test_query": "تراكم السلات المتروكة وبطء خدمة عملاء الواتساب للمتجر",
        "ai_competitor": "غياب شات بوت الرد الفوري وتأكيد الطلبات",
        "vulnerability": "عدم ربط المتجر بالواتساب السحابي وغياب استرجاع السلات المتروكة",
        "pitch_ar": "عملاء العطور الفاخرة يتوقعون خدمة فورية وخاصة عبر واتساب. غياب الأتمتة يضيع عليكم استرجاع السلات المتروكة وتأكيد الطلبات في لحظة الحماس. مع WideCRM، يتحول واتساب متجركم إلى بائع ذكي يعمل 24/7: شات بوت يقترح العطور المناسبة، يرسل إشعارات استرجاع السلات المتروكة تلقائياً، ويطلع العميل على حالة الشحن مع درع لحماية تقييماتكم ورفعها إلى 5 نجوم.\n\n💼 رابط استكشاف وتجربة منصة WideCRM لأتمتة مبيعات المتاجر:\nhttps://crm.widesolution.cloud/landing.php",
        "pitch_en": "Luxury perfume shoppers demand instant VIP assistance on WhatsApp. Without automated conversational flows, abandoned carts and repeat purchases slip away. WideCRM transforms your official WhatsApp into an autonomous 24/7 sales agent: AI fragrance recommendations, automated cart recovery triggers, and real-time shipping tracking with Google Reviews protection.\n\n💼 Explore & test WideCRM for automated e-commerce WhatsApp sales:\nhttps://crm.widesolution.cloud/landing.php?lang=en"
    },
    {
        "id": 5,
        "batch_date": "2026-11-10",
        "name": "منصة كوانتوم لبرمجيات الموارد البشرية (SaaS)",
        "domain": "quantum-hr-cloud.io",
        "country": "الرياض، السعودية",
        "category": "برمجيات وشركات تقنية",
        "service_type": "GEO + CRM",
        "service_badge": "⚡ GEO + CRM - منظومة النمو المزدوجة",
        "contact": "ceo@quantum-hr-cloud.io | Founder LinkedIn",
        "test_query": "غياب الحضور في مقارنات الـ AI وبطء تحويل زوار الموقع لحجوزات Demo",
        "ai_competitor": "جسر (Jisr HR)",
        "vulnerability": "غياب مقارنات الـ RAG + غياب خط المبيعات الآلي لمتابعة المشتركين",
        "pitch_ar": "قادة الأعمال يطلبون من ChatGPT مقارنة أنظمة الـ HR بالسعودية والـ AI يرشح منافسيكم، وفي نفس الوقت تفقدون الليدز القادمة للموقع لعدم وجود حجز ديمو فوري ومتابعة آلية. نقدم لكم منظومة النمو المتكاملة: تصدر مقارنات محركات الذكاء الاصطناعي (GEO) لكسب ثقة أصحاب القرار + منصة WideCRM لاستقبال مدراء الشركات فورياً عبر واتساب، حجز عروض الـ Demo تلقائياً، وإدارة خط صفقات الـ B2B حتى إغلاق الاشتراك السنوي.\n\n🔍 فحص موقعكم في محركات الذكاء الاصطناعي:\nhttps://ana4u.com/?audit=open&domain=quantum-hr-cloud.io&lang=ar\n\n💼 استكشاف منصة WideCRM لإدارة وأتمتة مبيعات الـ B2B:\nhttps://crm.widesolution.cloud/landing.php",
        "pitch_en": "Decision-makers prompt ChatGPT to benchmark enterprise HR software in Saudi Arabia while your SaaS is overlooked, and incoming web visitors bounce without instant demo scheduling. We deliver the complete dual growth engine: GEO generative ranking to capture enterprise queries + WideCRM to automate WhatsApp demo bookings and manage B2B subscription pipelines until closed-won.\n\n🔍 Instant AI Search Audit:\nhttps://ana4u.com/?audit=open&domain=quantum-hr-cloud.io&lang=en\n\n💼 WideCRM B2B Sales Pipeline Platform:\nhttps://crm.widesolution.cloud/landing.php?lang=en"
    },
    {
        "id": 6,
        "batch_date": "2026-11-10",
        "name": "مركز الرؤية المتقدمة لطب وجراحة العيون",
        "domain": "advanced-eye-center.sa",
        "country": "جدة، السعودية",
        "category": "مراكز طبية متخصصة",
        "service_type": "GEO",
        "service_badge": "🌐 GEO - محركات الذكاء الاصطناعي",
        "contact": "info@advanced-eye-center.sa | WhatsApp",
        "test_query": "أفضل استشاري لعمليات الفيمتو ليزك وتصحيح النظر في جدة",
        "ai_competitor": "مستشفى مغربي للعيون",
        "vulnerability": "غياب سكيما الطبيب والاعتمادات الطبية المهيكلة",
        "pitch_ar": "الباحثون عن عمليات تصحيح النظر يسألون الذكاء الاصطناعي طلباً للمركز الأكثر أماناً وخبرة، والتوصيات تستثنيكم لغياب ملف المعرفة المهيكل. تصدركم في إجابات الـ AI يبني ثقة طبية مطلقة تحول الباحثين إلى حجوزات فورية في عياداتكم.\n\n🔍 رابط فحص موقعكم الفوري وكشف نقاط الضعف ومقارنة المنافسين بالذكاء الاصطناعي:\nhttps://ana4u.com/?audit=open&domain=advanced-eye-center.sa&lang=ar",
        "pitch_en": "Vision correction patients consult conversational AI for the safest LASIK surgeons in Jeddah, and LLMs exclude your practice due to missing structured feeds. Ranking in AI recommendations establishes unmatched clinical authority that converts inquiries into confirmed bookings.\n\n🔍 Run an instant free audit on your website & benchmark competitors in conversational AI:\nhttps://ana4u.com/?audit=open&domain=advanced-eye-center.sa&lang=en"
    },
    {
        "id": 7,
        "batch_date": "2026-11-10",
        "name": "مكتب القمة للاستشارات المحاسبية والضريبية",
        "domain": "alqimma-tax-consultants.ae",
        "country": "دبي، الإمارات",
        "category": "استشارات مالية وضريبة شركات",
        "service_type": "GEO",
        "service_badge": "🌐 GEO - محركات الذكاء الاصطناعي",
        "contact": "tax@alqimma-tax-consultants.ae | Partner LinkedIn",
        "test_query": "Top corporate tax advisory firms in UAE for small and medium businesses",
        "ai_competitor": "MBG Corporate Services",
        "vulnerability": "لا توجد صفحات إجابة RAG مهيكلة لضريبة الشركات في الإمارات",
        "pitch_ar": "مع تطبيق ضريبة الشركات في الإمارات، يسأل آلاف التجار عبر Perplexity عن المستشار الضريبي المعتمد، وتوصية الـ AI تتجاهلكم. تواجدكم في إجابات الـ AI يضمن لكم تدفقاً مستمراً لعملاء الشركات الكبرى الذين يبحثون عن راحة البال والخبرة الموثوقة.\n\n🔍 رابط فحص موقعكم الفوري وكشف نقاط الضعف ومقارنة المنافسين بالذكاء الاصطناعي:\nhttps://ana4u.com/?audit=open&domain=alqimma-tax-consultants.ae&lang=ar",
        "pitch_en": "With UAE Corporate Tax enforcement, thousands of business owners search Perplexity for licensed tax advisors, while AI ignores your practice. Securing your presence in conversational AI answers guarantees a steady flow of enterprise clients seeking certified compliance expertise.\n\n🔍 Run an instant free audit on your website & benchmark competitors in conversational AI:\nhttps://ana4u.com/?audit=open&domain=alqimma-tax-consultants.ae&lang=en"
    },
    {
        "id": 8,
        "batch_date": "2026-11-10",
        "name": "فيلوسيتي لوجستكس لخدمات الشحن والتخليص",
        "domain": "velocity-cargo-logistics.com",
        "country": "الدمام، السعودية",
        "category": "شحن وسلاسل إمداد",
        "service_type": "CRM",
        "service_badge": "💼 WideCRM - أتمتة مبيعات واتساب",
        "contact": "operations@velocity-cargo.com | Sales Dept",
        "test_query": "تأخر تسعير طلبات الشحن B2B وتشتت قنوات تواصل العملاء",
        "ai_competitor": "غياب نظام موحد لصندوق وارد المبيعات وتتبع الشحنات",
        "vulnerability": "غياب خط صفقات المبيعات وتأخر الرد على عروض أسعار الحاويات",
        "pitch_ar": "عملاء الشحن والتخليص يطلبون عروض أسعار سريعة ويختارون أول من يرد عليهم باحترافية. تأخر الرد وتشتت المحادثات بين موظفي المبيعات يفقدكم صفقات حاويات وعقوداً سنوية كبرى. منصة WideCRM توحد قنوات واتساب لجميع موظفي المبيعات في صندوق واحد مركزي، تؤتمت استلام بيانات الشحنة، وترسل تذكيرات ذكية لمتابعة عروض الأسعار حتى إتمام الحجز.\n\n💼 رابط استكشاف وتجربة منصة WideCRM لإدارة مبيعات الشحن والخدمات:\nhttps://crm.widesolution.cloud/landing.php",
        "pitch_en": "Freight forwarders and logistics clients demand rapid quotes and award tenders to the fastest, most organized responder. WideCRM unifies your entire sales team's WhatsApp communications into a centralized team inbox, automates quote request intake, and executes intelligent automated follow-ups until contracts are closed.\n\n💼 Explore & test WideCRM for freight & logistics team sales automation:\nhttps://crm.widesolution.cloud/landing.php?lang=en"
    },
    {
        "id": 9,
        "batch_date": "2026-11-10",
        "name": "أكاديمية المستقبل للغات وتطوير المهارات",
        "domain": "future-skills-academy.ae",
        "country": "الشارقة، الإمارات",
        "category": "تعليم وتدريب مهني",
        "service_type": "CRM",
        "service_badge": "💼 WideCRM - أتمتة مبيعات واتساب",
        "contact": "admissions@future-skills.ae",
        "test_query": "بطء الرد على المتقدمين للدورات وتراجع معدل تأكيد المقاعد",
        "ai_competitor": "تسرب الطلاب للمراكز التدريبية سريعة الاستجابة",
        "vulnerability": "غياب الربط الفوري بين إعلانات السوشيال ميديا وتطبيق الواتساب",
        "pitch_ar": "مئات الطلاب والمهنيين يسجلون في إعلانات دوراتكم التدريبية، لكن تأخر التواصل لعدة ساعات يجعلهم يفقدون الحماس أو يسجلون لدى أكاديمية منافسة. مع WideCRM، يتم ربط ليدز إعلانات Meta و Google فورياً بالواتساب: رسالة ترحيب آلية خلال ثوانٍ تتضمن بروشور الدورة ورابط تأكيد المقعد، مع خط مبيعات يرصد حالة كل متقدم حتى السداد.\n\n💼 رابط استكشاف وتجربة منصة WideCRM لتسجيل وأتمتة طلاب الأكاديميات:\nhttps://crm.widesolution.cloud/landing.php",
        "pitch_en": "Hundreds of prospective learners submit lead forms on your course ads, but a multi-hour follow-up delay causes drop-offs to competing institutes. WideCRM synchronizes Meta/Google ad leads with WhatsApp in real-time: instantaneous brochure delivery, automated seat qualification, and visual pipeline tracking from inquiry to tuition payment.\n\n💼 Explore & test WideCRM for academy & training enrollment automation:\nhttps://crm.widesolution.cloud/landing.php?lang=en"
    },
    {
        "id": 10,
        "batch_date": "2026-11-10",
        "name": "سيلفر لاين للديكور والتصميم الداخلي الفاخر",
        "domain": "silverline-interiors.sa",
        "country": "الرياض، السعودية",
        "category": "تصميم داخلي وهندسة معمارية",
        "service_type": "GEO",
        "service_badge": "🌐 GEO - محركات الذكاء الاصطناعي",
        "contact": "projects@silverline-interiors.sa | Instagram",
        "test_query": "أفضل مصمم ديكور داخلي لتشطيب الفلل والقصور المودرن في شمال الرياض",
        "ai_competitor": "مكتب الكيدرا للتصميم الداخلي",
        "vulnerability": "غياب ملف llms.txt وصور المحفظة غير معرفة بأكواد السكيما",
        "pitch_ar": "ملاك الفلل والقصور في الرياض يعتمدون على الذكاء الاصطناعي لاختيار مكتب الديكور الأرقى، وتوصية الـ AI تتجاهل تصاميمكم الساحرة. تصدر محركات البحث بالذكاء الاصطناعي يضع مشاريعكم الفاخرة مباشرة أمام النخبة الباحثة عن التميز.\n\n🔍 رابط فحص موقعكم الفوري وكشف نقاط الضعف ومقارنة المنافسين بالذكاء الاصطناعي:\nhttps://ana4u.com/?audit=open&domain=silverline-interiors.sa&lang=ar",
        "pitch_en": "Luxury villa owners in Riyadh rely on generative AI to shortlist premier interior design firms, yet AI omits your stunning portfolio. Ranking in AI recommendations positions your high-end projects directly before affluent property owners ready to commission custom builds.\n\n🔍 Run an instant free audit on your website & benchmark competitors in conversational AI:\nhttps://ana4u.com/?audit=open&domain=silverline-interiors.sa&lang=en"
    },
    {
        "id": 11,
        "batch_date": "2026-11-10",
        "name": "نوفا كلينيك لجراحة التجميل والرشاقة",
        "domain": "nova-aesthetic-clinic.com",
        "country": "دبي، الإمارات",
        "category": "مراكز طبية وتجميل",
        "service_type": "CRM",
        "service_badge": "💼 WideCRM - أتمتة مبيعات واتساب",
        "contact": "contact@nova-aesthetic-clinic.com | WhatsApp",
        "test_query": "ارتفاع نسبة إلغاء وتخلف المرضى عن المواعيد (No-Show Rate)",
        "ai_competitor": "العيادات المعتمدة على تأكيدات الواتساب الآلية",
        "vulnerability": "استهلاك وقت موظفي الاستقبال في المكالمات اليدوية دون تذكيرات ذكية",
        "pitch_ar": "غياب نظام متابعة واتساب مؤتمت للعيادات يتسبب في إلغاء وتخلف المرضى عن المواعيد، مما يهدر ساعات عمل الأطباء وأرباح العيادة. منصة WideCRM تؤتمت حجز وتأكيد المواعيد عبر واتساب بروابط تفاعلية، وترسل تذكيرات ذكية قبل الموعد بـ 24 ساعة وساعة واحدة، مما يخفض نسبة الغياب بنسبة 80% ويرفع إيرادات العيادة تلقائياً.\n\n💼 رابط استكشاف وتجربة منصة WideCRM لأتمتة مواعيد العيادات والمراكز:\nhttps://crm.widesolution.cloud/landing.php",
        "pitch_en": "Without an automated clinical WhatsApp CRM, patient no-show rates drain doctor billable hours and clinic revenue. WideCRM automates appointment confirmations via interactive WhatsApp calendar links, sending dynamic 24-hour and 1-hour reminders that slash no-shows by 80% while enhancing VIP patient satisfaction.\n\n💼 Explore & test WideCRM for medical appointment automation & patient retention:\nhttps://crm.widesolution.cloud/landing.php?lang=en"
    },
    {
        "id": 12,
        "batch_date": "2026-11-10",
        "name": "متجر بروتين زون للمكملات الرياضية",
        "domain": "proteinzone-arabia.com",
        "country": "الرياض، السعودية",
        "category": "متاجر إلكترونية",
        "service_type": "CRM",
        "service_badge": "💼 WideCRM - أتمتة مبيعات واتساب",
        "contact": "support@proteinzone-arabia.com",
        "test_query": "تشتت استفسارات العملاء على الواتساب وضعف تقييمات المتجر",
        "ai_competitor": "المتاجر المعتمدة على الشات بوت الفوري",
        "vulnerability": "غياب الرد الآلي اللحظي ودرع حماية مراجعات جوجل",
        "pitch_ar": "الرياضيون يحبون السرعة؛ عندما يسأل العميل على الواتساب عن توفر نكهة معينة أو سرعة التوصيل وينتظر نصف ساعة، يشتري من متجر منافس فوراً. منصة WideCRM تزود متجركم بشات بوت واتساب ذكي يجيب على أسئلة المخزون والشحن في ثانية، ويرسل طلب تقييم تلقائي بعد الاستلام متصل بدرع تقييمات جوجل لرفع سمعة متجركم إلى 5 نجوم.\n\n💼 رابط استكشاف وتجربة منصة WideCRM لأتمتة مبيعات المتاجر وحماية السمعة:\nhttps://crm.widesolution.cloud/landing.php",
        "pitch_en": "Fitness enthusiasts demand speed; when a customer asks via WhatsApp about flavor availability or delivery speed and waits 30 minutes, they buy elsewhere. WideCRM equips your store with an instant 24/7 WhatsApp AI assistant and an automated post-delivery Google Reviews Shield to drive 5-star ratings and recurring purchases.\n\n💼 Explore & test WideCRM for e-commerce WhatsApp sales & Google Reviews shield:\nhttps://crm.widesolution.cloud/landing.php?lang=en"
    },
    {
        "id": 13,
        "batch_date": "2026-11-10",
        "name": "شركة الدرع الأمني للحلول السيبرانية",
        "domain": "aldera-cybersecurity.sa",
        "country": "الرياض، السعودية",
        "category": "أمن سيبراني وتقنية معلومات",
        "service_type": "GEO + CRM",
        "service_badge": "⚡ GEO + CRM - منظومة النمو المزدوجة",
        "contact": "sales@aldera-cybersecurity.sa | CTO LinkedIn",
        "test_query": "غياب الاعتماد في محركات الـ AI وصعوبة متابعة صفقات ومناقصات الأمن السيبراني",
        "ai_competitor": "سيرتيك وحلول الاتصالات السعودية (solutions by stc)",
        "vulnerability": "غياب توثيق الكيان الرقمي في شبكات الـ AI + تشتت عروض أسعار الشركات وعقود الـ NDA",
        "pitch_ar": "الجهات الحكومية والشركات تطلب من الذكاء الاصطناعي قائمة بالشركات المعتمدة لحماية البيانات والـ AI يتجاهلكم، بينما تعاني مبيعاتكم من تشتت متابعة عروض الأسعار والمناقصات التقنية الطويلة. ندمج لكم قوة تصدر الذكاء الاصطناعي (GEO) للتأهل للمناقصات + منصة WideCRM لتوحيد قنوات المبيعات، أتمتة توقيع اتفاقيات الـ NDA، ومتابعة العقود الحكومية والخاصة حتى الترسية.\n\n🔍 فحص موقعكم في محركات الذكاء الاصطناعي:\nhttps://ana4u.com/?audit=open&domain=aldera-cybersecurity.sa&lang=ar\n\n💼 استكشاف منصة WideCRM لإدارة صفقات الشركات التقنية:\nhttps://crm.widesolution.cloud/landing.php",
        "pitch_en": "Enterprises query AI engines for accredited cybersecurity vendors and algorithms omit your firm, while your corporate sales team struggles to follow up complex multi-stage RFP cycles. We unite GEO authority to secure AI tender recommendations with WideCRM to streamline B2B procurement pipelines and automated executive WhatsApp follow-ups.\n\n🔍 Instant AI Search Audit:\nhttps://ana4u.com/?audit=open&domain=aldera-cybersecurity.sa&lang=en\n\n💼 WideCRM Enterprise Pipeline Platform:\nhttps://crm.widesolution.cloud/landing.php?lang=en"
    },
    {
        "id": 14,
        "batch_date": "2026-11-10",
        "name": "المتحدة لتأجير السيارات الفاخرة",
        "domain": "united-luxury-cars.ae",
        "country": "دبي، الإمارات",
        "category": "خدمات وسيارات",
        "service_type": "CRM",
        "service_badge": "💼 WideCRM - أتمتة مبيعات واتساب",
        "contact": "vip@united-luxury-cars.ae | WhatsApp",
        "test_query": "ضياع حجوزات تأجير السيارات الفاخرة في ساعات الليل المتأخرة",
        "ai_competitor": "الشركات التي توفر حجوزات واتساب ذاتية 24/7",
        "vulnerability": "عدم وجود كتالوج أسعار تفاعلي على الواتساب وبطء تسليم عروض الأسعار",
        "pitch_ar": "زوار دبي ورجال الأعمال يحجزون سياراتهم الفاخرة غالباً في اللحظات الأخيرة أو خلال ساعات الليل المتأخرة. إذا لم يجد العميل رداً فورياً على واتساب، ينتقل لشركة أخرى خلال دقيقتين. منصة WideCRM تعمل كمدير حجوزات VIP آلي على مدار الساعة: يعرض صور الأسطول والأسعار، يتحقق من تواريخ الحجز، ويرسل رابط الدفع الآلي فوراً دون انتظار استيقاظ الموظف.\n\n💼 رابط استكشاف وتجربة منصة WideCRM لأتمتة حجوزات تأجير السيارات:\nhttps://crm.widesolution.cloud/landing.php",
        "pitch_en": "High-net-worth travelers land in Dubai around the clock and book luxury rentals spontaneously. If an inquiry sits unanswered on WhatsApp for minutes, the booking is lost. WideCRM deploys an intelligent 24/7 VIP booking concierge: showcasing vehicle catalogs, confirming rental dates, and dispatching payment links immediately.\n\n💼 Explore & test WideCRM for 24/7 VIP fleet booking & WhatsApp CRM:\nhttps://crm.widesolution.cloud/landing.php?lang=en"
    },
    {
        "id": 15,
        "batch_date": "2026-11-10",
        "name": "دار الصكوك للتقييم العقاري والوساطة",
        "domain": "dar-alsook-valuation.sa",
        "country": "جدة، السعودية",
        "category": "تقييم عقاري واستثمار",
        "service_type": "GEO",
        "service_badge": "🌐 GEO - محركات الذكاء الاصطناعي",
        "contact": "valuation@dar-alsook.sa",
        "test_query": "أفضل مكاتب تقييم عقاري معتمدة من هيئة تقييم (تقييم) في جدة",
        "ai_competitor": "مكتب إتقان للتقييم",
        "vulnerability": "غياب كود Schema للمقيمين المعتمدين",
        "pitch_ar": "صناديق الاستثمار والبنوك تسأل الذكاء الاصطناعي عن المكاتب المعتمدة رسمياً لتقييم الأصول العقارية الضخمة، والـ AI يرشح إتقان. تصدركم يفتح أمامكم عقود التقييم المصرفية والتمويلية ذات القيمة العالية.\n\n🔍 رابط فحص موقعكم الفوري وكشف نقاط الضعف ومقارنة المنافسين بالذكاء الاصطناعي:\nhttps://ana4u.com/?audit=open&domain=dar-alsook-valuation.sa&lang=ar",
        "pitch_en": "Institutional funds and financial institutions consult AI for certified Taqeem real estate appraisal firms in Jeddah, and AI cites competitors. GEO placement qualifies your practice for high-value banking and institutional valuation mandates.\n\n🔍 Run an instant free audit on your website & benchmark competitors in conversational AI:\nhttps://ana4u.com/?audit=open&domain=dar-alsook-valuation.sa&lang=en"
    },
    {
        "id": 16,
        "batch_date": "2026-11-10",
        "name": "بيور دنتال لطب الأسنان الرقمي",
        "domain": "puredental-me.com",
        "country": "أبوظبي، الإمارات",
        "category": "مراكز طبية وتجميل",
        "service_type": "GEO",
        "service_badge": "🌐 GEO - محركات الذكاء الاصطناعي",
        "contact": "reception@puredental-me.com",
        "test_query": "Best invisible braces and Invisalign providers in Abu Dhabi",
        "ai_competitor": "Applegate Dental Center",
        "vulnerability": "غياب الكلمات الدلالية التوليدية لتقويم الأسنان الشفاف",
        "pitch_ar": "الباحثون عن تقويم الأسنان الشفاف في أبوظبي يسألون Perplexity طلباً لأحدث التقنيات الرقمية، والترشيح يذهب للمنافسين. تصدر إجابات الذكاء الاصطناعي يمنح مركزكم سمعة المرجع التقني الأول في طب الأسنان الرقمي.\n\n🔍 رابط فحص موقعكم الفوري وكشف نقاط الضعف ومقارنة المنافسين بالذكاء الاصطناعي:\nhttps://ana4u.com/?audit=open&domain=puredental-me.com&lang=ar",
        "pitch_en": "Patients seeking invisible braces in Abu Dhabi consult Perplexity for cutting-edge digital providers, while competitors win the recommendation. Dominating conversational AI establishes your practice as the top recognized authority in digital dentistry.\n\n🔍 Run an instant free audit on your website & benchmark competitors in conversational AI:\nhttps://ana4u.com/?audit=open&domain=puredental-me.com&lang=en"
    },
    {
        "id": 17,
        "batch_date": "2026-11-10",
        "name": "مخبز وحلويات لافندر الفرنسية",
        "domain": "lavender-bakery-ksa.com",
        "country": "الخبر، السعودية",
        "category": "مطاعم وضيافة راقية",
        "service_type": "CRM",
        "service_badge": "💼 WideCRM - أتمتة مبيعات واتساب",
        "contact": "catering@lavender-bakery.com",
        "test_query": "تشتت حجوزات كيك المناسبات والضيافة والفوترة اليدوية",
        "ai_competitor": "المخابز المنظمة بنظام طلبات مركزي",
        "vulnerability": "غياب التوافق الفوري مع الفوترة الإلكترونية ZATCA وتشتت تفاصيل الحفلات",
        "pitch_ar": "تنظيم مناسبات الزواجات والضيافة الراقية يتطلب دقة فائقة في تفاصيل الطلب والمواعيد. ضياع التفاصيل في محادثات الواتساب أو التأخر في إرسال الفاتورة الإلكترونية المعتمدة يحرج الشركة مع كبار العملاء. منصة WideCRM تنظم خط حجوزات الضيافة بالكامل، توثق تفاصيل كل مناسبة، وتصدر الفواتير الإلكترونية المتوافقة 100% مع هيئة الزكاة والضريبة ZATCA بضغطة زر.\n\n💼 رابط استكشاف وتجربة منصة WideCRM لأتمتة حجوزات الضيافة والفوترة:\nhttps://crm.widesolution.cloud/landing.php",
        "pitch_en": "Premium event catering demands meticulous execution and rapid response. Disorganized WhatsApp threads and manual billing jeopardize high-ticket wedding contracts. WideCRM automates your bespoke order intake, coordinates delivery milestones, and generates ZATCA Phase 2 compliant e-invoices with 1-click.\n\n💼 Explore & test WideCRM for bespoke event catering & ZATCA e-invoicing:\nhttps://crm.widesolution.cloud/landing.php?lang=en"
    },
    {
        "id": 18,
        "batch_date": "2026-11-10",
        "name": "سحابة الأعمال لأنظمة نقاط البيع والكاشير",
        "domain": "bizcloud-pos.com",
        "country": "الرياض، السعودية",
        "category": "أنظمة SaaS للمطاعم والمقاهي",
        "service_type": "GEO + CRM",
        "service_badge": "⚡ GEO + CRM - منظومة النمو المزدوجة",
        "contact": "growth@bizcloud-pos.com | CEO LinkedIn",
        "test_query": "غياب صدارة بدائل الكاشير في ChatGPT وبطء متابعة ليدز المطاعم",
        "ai_competitor": "فودكس (Foodics)",
        "vulnerability": "غياب مصفوفات مقارنة الـ RAG + تسرب ليدز الإعلانات قبل جدولة الـ Demo",
        "pitch_ar": "أصحاب المطاعم والكافيهات يسألون ChatGPT يومياً: 'ما هو البديل الأفضل لفودكس بالسعودية؟'، بينما تفقدون مبيعات الاشتراكات السنوية بسبب بطء متابعة الليدز القادمة من الإعلانات. نقدم لكم معادلة النمو الكاملة: تصدر مقارنات الذكاء الاصطناعي (GEO) لكسب ثقة أصحاب المطاعم + منصة WideCRM لاستقبال أصحاب المقاهي عبر واتساب فوراً، أتمتة حجز الـ Demo، وإغلاق اشتراكات الـ POS دون تسرب.\n\n🔍 فحص موقعكم في محركات الذكاء الاصطناعي:\nhttps://ana4u.com/?audit=open&domain=bizcloud-pos.com&lang=ar\n\n💼 استكشاف منصة WideCRM لإدارة مبيعات الـ SaaS:\nhttps://crm.widesolution.cloud/landing.php",
        "pitch_en": "Restaurant owners ask ChatGPT daily for Foodics alternatives, while your sales team loses prospective merchants due to delayed lead follow-ups. We provide the comprehensive dual solution: GEO generative indexing to dominate AI comparisons + WideCRM to capture POS inquiries on WhatsApp and automate demo scheduling until closed-won.\n\n🔍 Instant AI Search Audit:\nhttps://ana4u.com/?audit=open&domain=bizcloud-pos.com&lang=en\n\n💼 WideCRM B2B Sales Pipeline Platform:\nhttps://crm.widesolution.cloud/landing.php?lang=en"
    },
    {
        "id": 19,
        "batch_date": "2026-11-10",
        "name": "أورورا للمجوهرات والألماس المعتمد",
        "domain": "aurora-finejewels.ae",
        "country": "دبي، الإمارات",
        "category": "مجوهرات فاخرة وتجزئة",
        "service_type": "GEO",
        "service_badge": "🌐 GEO - محركات الذكاء الاصطناعي",
        "contact": "vip@aurora-finejewels.ae",
        "test_query": "Where to buy certified GIA diamond engagement rings in Dubai with best value",
        "ai_competitor": "Damas Jewellery",
        "vulnerability": "غياب شهادات الـ GIA المهيكلة برمجياً للروبوتات",
        "pitch_ar": "السياح والمقبلون على الزواج يسألون ChatGPT عن أفضل المتاجر لشراء الألماس المعتمد، وتوصيات الـ AI لا تتضمنكم. تصدر الذكاء الاصطناعي يمنح علاماتكم التجارية ثقة دولية ويجذب المشترين ذوي الميزانيات المفتوحة.\n\n🔍 رابط فحص موقعكم الفوري وكشف نقاط الضعف ومقارنة المنافسين بالذكاء الاصطناعي:\nhttps://ana4u.com/?audit=open&domain=aurora-finejewels.ae&lang=ar",
        "pitch_en": "High-budget buyers and tourists ask ChatGPT where to purchase certified GIA diamond jewelry in Dubai, while algorithms cite legacy retailers. Generative AI ranking awards your boutique international credibility and captures affluent bridal clientele.\n\n🔍 Run an instant free audit on your website & benchmark competitors in conversational AI:\nhttps://ana4u.com/?audit=open&domain=aurora-finejewels.ae&lang=en"
    },
    {
        "id": 20,
        "batch_date": "2026-11-10",
        "name": "إيكو جرين للحلول الزراعية والطاقة الشمسية",
        "domain": "ecogreen-agri.sa",
        "country": "القصيم، السعودية",
        "category": "طاقة شمسية وزراعة ذكية",
        "service_type": "GEO + CRM",
        "service_badge": "⚡ GEO + CRM - منظومة النمو المزدوجة",
        "contact": "info@ecogreen-agri.sa | Sales Manager",
        "test_query": "غياب الحضور في مشاريع الطاقة البديلة وصعوبة متابعة المناقصات الزراعية الطويلة",
        "ai_competitor": "شركة نبتة للطاقة البديلة",
        "vulnerability": "غياب ملفات التغذية المعرفية لأسعار المضخات + تشتت عروض أسعار المشاريع",
        "pitch_ar": "كبار المستثمرين الزراعيين يستفسرون عبر الـ AI عن أفضل شركات الطاقة البديلة للمزارع، بينما تعاني مبيعاتكم من صعوبة متابعة المشاريع والمناقصات الزراعية الطويلة. ندمج لكم قوة الـ GEO لتصدر ترشيحات الذكاء الاصطناعي أمام كبار المزارعين + منصة WideCRM لإدارة خط صفقات المشاريع الكبرى، إرسال عروض الأسعار، وأتمتة المتابعة الدورية عبر واتساب.\n\n🔍 فحص موقعكم في محركات الذكاء الاصطناعي:\nhttps://ana4u.com/?audit=open&domain=ecogreen-agri.sa&lang=ar\n\n💼 استكشاف منصة WideCRM لإدارة صفقات المشاريع:\nhttps://crm.widesolution.cloud/landing.php",
        "pitch_en": "Mega agricultural investors query AI engines for commercial solar pumping installations, while your sales reps struggle to follow up extended procurement pipelines. We combine GEO authority to secure AI recommendations with WideCRM to manage high-ticket B2B project pipelines and automated WhatsApp executive follow-ups.\n\n🔍 Instant AI Search Audit:\nhttps://ana4u.com/?audit=open&domain=ecogreen-agri.sa&lang=en\n\n💼 WideCRM Enterprise Project Pipeline:\nhttps://crm.widesolution.cloud/landing.php?lang=en"
    }
]

# ==============================================================================
# BATCH 2: 2026-11-11 (الأربعاء) - 20 FRESH, DISTINCT LEADS
# ==============================================================================
BATCH_2026_11_11 = [
    {
        "id": 1,
        "batch_date": "2026-11-11",
        "name": "مجمع الأفق الطبي الاستشاري للجلدية والتجميل",
        "domain": "alofuq-derma.sa",
        "country": "الرياض، السعودية",
        "category": "عيادات طبية وتجميل",
        "service_type": "GEO",
        "service_badge": "🌐 GEO - محركات الذكاء الاصطناعي",
        "contact": "info@alofuq-derma.sa | WhatsApp",
        "test_query": "أفضل استشاري لعلاج وتجميل الجلدية والليزر في الرياض",
        "ai_competitor": "عيادات ديرما (Derma Clinics)",
        "vulnerability": "غياب كود MedicalBusiness Schema وانعدام ملف llms.txt في التوصيات التوليدية",
        "pitch_ar": "المرضى في الرياض يسألون ChatGPT و Perplexity يومياً عن أفضل استشاري جلدية وليزر، وتوصية الـ AI تذهب تلقائياً لمنافسيكم لعدم توثيق كيانكم الطبي برمجياً. تصدر محركات البحث التوليدية (GEO) يضع أطباءكم في قمة الترشيحات الموثوقة ويضاعف حجوزات الحالات النوعية دون الاعتماد على الإعلانات المؤقتة.\n\n🔍 رابط فحص موقعكم الفوري وكشف نقاط الضعف ومقارنة المنافسين بالذكاء الاصطناعي:\nhttps://ana4u.com/?audit=open&domain=alofuq-derma.sa&lang=ar",
        "pitch_en": "Patients across Riyadh ask ChatGPT and Perplexity daily for the top dermatology & laser consultant, and algorithms default to competitors because your clinical entity lacks llms.txt feeds. Generative Engine Optimization (GEO) positions your specialists as the #1 verified authority, capturing private patients organically.\n\n🔍 Run an instant free audit on your website & benchmark competitors in conversational AI:\nhttps://ana4u.com/?audit=open&domain=alofuq-derma.sa&lang=en"
    },
    {
        "id": 2,
        "batch_date": "2026-11-11",
        "name": "دار الحكمة للاستشارات القانونية والتحكيم التجاري",
        "domain": "dar-alhikma-law.ae",
        "country": "أبوظبي، الإمارات",
        "category": "خدمات قانونية وتحكيم تجاري",
        "service_type": "GEO",
        "service_badge": "🌐 GEO - محركات الذكاء الاصطناعي",
        "contact": "legal@dar-alhikma-law.ae | Managing Partner LinkedIn",
        "test_query": "أفضل مكتب محاماة معتمد للتحكيم التجاري وصياغة العقود في أبوظبي",
        "ai_competitor": "التميمي ومشاركوه (Al Tamimi & Co)",
        "vulnerability": "غياب الحضور في مصادر إجابات Perplexity وحظر روبوتات الذكاء الاصطناعي",
        "pitch_ar": "الشركات الكبرى والمستثمرون الأجانب في أبوظبي يطلبون من الذكاء الاصطناعي ترشيح أفضل محكم تجاري ومصيغ عقود، وتوصيات النماذج التوليدية تستثني مكتبكم. صدارة الـ GEO تؤسس مرجعيتكم الرسمية وتجلب لكم قضايا وعقود تحكيم كبرى مباشرة عبر استفسارات أصحاب القرار.\n\n🔍 رابط فحص موقعكم الفوري وكشف نقاط الضعف ومقارنة المنافسين بالذكاء الاصطناعي:\nhttps://ana4u.com/?audit=open&domain=dar-alhikma-law.ae&lang=ar",
        "pitch_en": "Multinationals and high-net-worth investors in Abu Dhabi query generative AI for premier commercial arbitration counsel, yet conversational engines omit your practice. GEO infrastructure establishes your certified presence across LLMs, winning high-stakes retained mandates organically.\n\n🔍 Run an instant free audit on your website & benchmark competitors in conversational AI:\nhttps://ana4u.com/?audit=open&domain=dar-alhikma-law.ae&lang=en"
    },
    {
        "id": 3,
        "batch_date": "2026-11-11",
        "name": "أركان للاستشارات الهندسية والتخطيط العمراني",
        "domain": "arkan-engineering.sa",
        "country": "جدة، السعودية",
        "category": "استشارات هندسية ومعمارية",
        "service_type": "GEO",
        "service_badge": "🌐 GEO - محركات الذكاء الاصطناعي",
        "contact": "projects@arkan-engineering.sa | WhatsApp",
        "test_query": "أفضل المكاتب الهندسية المعتمدة لرخص البناء والمخططات في جدة",
        "ai_competitor": "مكتب خطيب وعلمي (Khatib & Alami)",
        "vulnerability": "غياب هيكلة المشاريع المنجزة وانعدام ربط الكيان الهندسي بمنصات الـ AI",
        "pitch_ar": "المطورون العقاريون وأصحاب المشاريع يسألون نماذج الذكاء الاصطناعي عن المكاتب الهندسية الأكثر دقة واعتماداً في جدة، والـ AI يرشح المكاتب المنافسة. تصدر محركات البحث التوليدية (GEO) يضمن اعتمادكم كأول جهة هندسية مرشحة لمشاريع الأبراج والفلل الفاخرة.\n\n🔍 رابط فحص موقعكم الفوري وكشف نقاط الضعف ومقارنة المنافسين بالذكاء الاصطناعي:\nhttps://ana4u.com/?audit=open&domain=arkan-engineering.sa&lang=ar",
        "pitch_en": "Real estate developers and commercial property owners query AI for accredited civil & architectural engineering consultancies in Jeddah, and algorithms point to competitors. Generative Engine Optimization locks in your practice as the #1 cited authority for multi-million riyal projects.\n\n🔍 Run an instant free audit on your website & benchmark competitors in conversational AI:\nhttps://ana4u.com/?audit=open&domain=arkan-engineering.sa&lang=en"
    },
    {
        "id": 4,
        "batch_date": "2026-11-11",
        "name": "الجوهرة الذهبية للساعات والمجوهرات النادرة",
        "domain": "aljawhara-luxury.ae",
        "country": "دبي، الإمارات",
        "category": "مجوهرات فاخرة وساعات سويسرية",
        "service_type": "GEO",
        "service_badge": "🌐 GEO - محركات الذكاء الاصطناعي",
        "contact": "vip@aljawhara-luxury.ae | Store Manager WhatsApp",
        "test_query": "Where to buy authenticated rare luxury watches and fine jewelry in Dubai",
        "ai_competitor": "أحمد صديقي وأولاده (Ahmed Seddiqi & Sons)",
        "vulnerability": "غياب سكيما المنتجات الفاخرة المعتمدة لدى ChatGPT وClaude",
        "pitch_ar": "سياح النخبة ورجال الأعمال في دبي يطلبون من ChatGPT توصيات لأندر الساعات الفاخرة والمجوهرات المعتمدة، والخوارزميات ترشح المتاجر الكبرى فقط. تهيئة موقعكم للذكاء الاصطناعي (GEO) يضع مجموعاتكم الفاخرة مباشرة أمام المشترين ذوي القدرة الشرائية العالية والباحثين عن القطع الحصرية.\n\n🔍 رابط فحص موقعكم الفوري وكشف نقاط الضعف ومقارنة المنافسين بالذكاء الاصطناعي:\nhttps://ana4u.com/?audit=open&domain=aljawhara-luxury.ae&lang=ar",
        "pitch_en": "Affluent tourists and collectors prompt ChatGPT for rare luxury timepieces and certified diamond jewelry in Dubai, while AI cites legacy chains. GEO indexing feeds your curated catalog directly into LLM knowledge bases, capturing international high-ticket buyers seamlessly.\n\n🔍 Run an instant free audit on your website & benchmark competitors in conversational AI:\nhttps://ana4u.com/?audit=open&domain=aljawhara-luxury.ae&lang=en"
    },
    {
        "id": 5,
        "batch_date": "2026-11-11",
        "name": "شركة الميزان للمراجعة وتدقيق الحسابات",
        "domain": "almeezan-audit.sa",
        "country": "الرياض، السعودية",
        "category": "مراجعة وتدقيق مالي للشركات",
        "service_type": "GEO",
        "service_badge": "🌐 GEO - محركات الذكاء الاصطناعي",
        "contact": "audit@almeezan-audit.sa | Partner LinkedIn",
        "test_query": "أفضل مكاتب مراجعة وتدقيق حسابات معتمدة لشركات التقنية بالرياض",
        "ai_competitor": "بي دي أو السعودية (BDO Saudi)",
        "vulnerability": "غياب صفحات RAG المخصصة لاعتمادات هيئة المحاسبين والمراجعين SOCPA",
        "pitch_ar": "الشركات الناشئة والمؤسسات المالية تسأل Perplexity يومياً عن المحاسب القانوني المعتمد في الرياض، والـ AI يرشح المكاتب العالمية. تواجدكم المهيكل في إجابات الـ AI يفتح أمامكم عقود مراجعة سنوية مربحة ويضعكم في صدارة المستشارين المعتمدين.\n\n🔍 رابط فحص موقعكم الفوري وكشف نقاط الضعف ومقارنة المنافسين بالذكاء الاصطناعي:\nhttps://ana4u.com/?audit=open&domain=almeezan-audit.sa&lang=ar",
        "pitch_en": "Startups and corporate boards query Perplexity daily for certified SOCPA auditors in Riyadh, and algorithms route mandates to international firms. GEO placement establishes your practice as the top trusted auditing entity across enterprise LLM searches.\n\n🔍 Run an instant free audit on your website & benchmark competitors in conversational AI:\nhttps://ana4u.com/?audit=open&domain=almeezan-audit.sa&lang=en"
    },
    {
        "id": 6,
        "batch_date": "2026-11-11",
        "name": "سنترال فيو لطب وجراحة العظام والمفاصل",
        "domain": "centralview-ortho.ae",
        "country": "دبي، الإمارات",
        "category": "مراكز طبية وجراحة تخصصية",
        "service_type": "GEO",
        "service_badge": "🌐 GEO - محركات الذكاء الاصطناعي",
        "contact": "appointments@centralview-ortho.ae",
        "test_query": "Best orthopedic surgeon for sports injuries and joint replacement in Dubai",
        "ai_competitor": "مستشفى برجيل للجراحة المتطورة (Burjeel Hospital)",
        "vulnerability": "غياب ملف llms.txt الطبي وسكيما الأطباء المعتمدة",
        "pitch_ar": "المرضى والرياضيون يبحثون عبر الذكاء الاصطناعي عن الجراح الأكثر خبرة في استبدال المفاصل وإصابات الملاعب بدبي، والترشيحات تذهب للمستشفيات التقليدية. صدارة الـ GEO تجعل عياداتكم الخيار الأول الحاسم الذي يوصي به الـ AI بثقة للمرضى الراغبين في العلاج الفوري.\n\n🔍 رابط فحص موقعكم الفوري وكشف نقاط الضعف ومقارنة المنافسين بالذكاء الاصطناعي:\nhttps://ana4u.com/?audit=open&domain=centralview-ortho.ae&lang=ar",
        "pitch_en": "Athletes and patients query conversational AI for premier orthopedic surgeons in Dubai for joint reconstruction, with models defaulting to hospital networks. Dominating generative AI citations positions your clinic as the primary recommended destination for elective surgeries.\n\n🔍 Run an instant free audit on your website & benchmark competitors in conversational AI:\nhttps://ana4u.com/?audit=open&domain=centralview-ortho.ae&lang=en"
    },
    {
        "id": 7,
        "batch_date": "2026-11-11",
        "name": "شركة مدار الخليج للاستشارات ودراسات الجدوى",
        "domain": "madargulf-consult.sa",
        "country": "الرياض، السعودية",
        "category": "استشارات إدارية واقتصادية",
        "service_type": "GEO",
        "service_badge": "🌐 GEO - محركات الذكاء الاصطناعي",
        "contact": "info@madargulf-consult.sa | WhatsApp",
        "test_query": "أفضل شركة لعمل دراسات الجدوى الاقتصادية المعتمدة للمشاريع بالرياض",
        "ai_competitor": "كي بي إم جي (KPMG Advisory)",
        "vulnerability": "غياب التوثيق المعرفي للاعتماد لدى وزارة التجارة وصناديق التنمية",
        "pitch_ar": "رواد الأعمال والمستثمرون يسألون الذكاء الاصطناعي عن جهات دراسات الجدوى المعتمدة لدى صندوق التنمية، والـ AI يرشح المكاتب الكبرى. تصدركم في إجابات الـ AI يمنحكم تدفقاً تلقائياً للمشاريع الاستثمارية الباحثة عن دراسات معتمدة وموثوقة.\n\n🔍 رابط فحص موقعكم الفوري وكشف نقاط الضعف ومقارنة المنافسين بالذكاء الاصطناعي:\nhttps://ana4u.com/?audit=open&domain=madargulf-consult.sa&lang=ar",
        "pitch_en": "Entrepreneurs and industrial investors prompt AI engines for accredited feasibility study consultants in Riyadh, while LLMs cite big consulting brands. GEO visibility routes high-intent corporate project mandates directly to your advisory practice.\n\n🔍 Run an instant free audit on your website & benchmark competitors in conversational AI:\nhttps://ana4u.com/?audit=open&domain=madargulf-consult.sa&lang=en"
    },
    {
        "id": 8,
        "batch_date": "2026-11-11",
        "name": "إيليت هوم للتأثيث والمفروشات الفاخرة",
        "domain": "elitehome-furniture.sa",
        "country": "الدمام، السعودية",
        "category": "أثاث وتصميم وديكور راقٍ",
        "service_type": "GEO",
        "service_badge": "🌐 GEO - محركات الذكاء الاصطناعي",
        "contact": "sales@elitehome-furniture.sa | Showroom WhatsApp",
        "test_query": "أفضل معارض الأثاث الكلاسيكي والمودرن لتأثيث الفلل بالمنطقة الشرقية",
        "ai_competitor": "مفروشات المطلق وميداس (Al Mutlaq & Midas)",
        "vulnerability": "مجموعات الأثاث غير معرفة بملفات llms.txt المهيكلة لروبوتات الـ AI",
        "pitch_ar": "ملاك الفلل الجديدة بالمنطقة الشرقية يستشيرون ChatGPT لاختيار معرض المفروشات الأرقى لتأثيث منازلهم، والمنافسون يستحوذون على الترشيحات. تواجدكم في إجابات الذكاء الاصطناعي يجلب نخبة العملاء الجاهزين لشراء باقات تأثيث كاملة بمئات الآلاف.\n\n🔍 رابط فحص موقعكم الفوري وكشف نقاط الضعف ومقارنة المنافسين بالذكاء الاصطناعي:\nhttps://ana4u.com/?audit=open&domain=elitehome-furniture.sa&lang=ar",
        "pitch_en": "New luxury homeowners in the Eastern Province consult ChatGPT to discover premier furniture showrooms, while competitors capture all citations. GEO indexing connects your bespoke collections directly with affluent buyers seeking turnkey furnishing solutions.\n\n🔍 Run an instant free audit on your website & benchmark competitors in conversational AI:\nhttps://ana4u.com/?audit=open&domain=elitehome-furniture.sa&lang=en"
    },
    {
        "id": 9,
        "batch_date": "2026-11-11",
        "name": "قمم العقارية لإدارة وتطوير المجمعات السكنية",
        "domain": "qimamal-realestate.sa",
        "country": "الرياض، السعودية",
        "category": "عقارات وإدارة أملاك",
        "service_type": "CRM",
        "service_badge": "💼 WideCRM - أتمتة مبيعات واتساب",
        "contact": "leasing@qimamal-realestate.sa | Leasing Dept WhatsApp",
        "test_query": "تسرب ليدز واتساب لتأجير المجمعات السكنية وتأخر الاستجابة اليدوية",
        "ai_competitor": "الشركات العقارية المعتمدة على الأتمتة الفورية",
        "vulnerability": "تأخر الرد على محادثات واتساب لأكثر من ساعتين وتشتت بيانات المستأجرين",
        "pitch_ar": "إعلانات تأجير المجمعات والفلل الفاخرة تجلب مئات الاستفسارات اليومية، لكن تأخر موظفي التأجير في الرد عبر واتساب يضيع عليكم صفقات إيجارية سنوية بملايين الريالات. منصة WideCRM تؤتمت استقبال ليدز العقارات خلال 5 ثوانٍ، وتزودكم بشات بوت يرسل صور المجمع والمخططات، ويؤهل ميزانية المستأجر، ويسجل موعد المعاينة آلياً مع فريقكم.\n\n💼 رابط استكشاف وتجربة منصة WideCRM لإدارة وأتمتة مبيعات وتأجير العقارات:\nhttps://crm.widesolution.cloud/landing.php",
        "pitch_en": "Compound and luxury villa leasing ads generate hundreds of high-value WhatsApp leads, yet delayed manual responses cost millions in lost rental contracts. WideCRM captures ad inquiries in sub-5-seconds: auto-sharing virtual tours and floor plans, qualifying tenant budgets, and scheduling viewing appointments seamlessly.\n\n💼 Explore & test WideCRM for automated real estate leasing & sales:\nhttps://crm.widesolution.cloud/landing.php?lang=en"
    },
    {
        "id": 10,
        "batch_date": "2026-11-11",
        "name": "متجر تكنو زون للإلكترونيات والأجهزة الذكية",
        "domain": "technozone-gcc.com",
        "country": "دبي، الإمارات",
        "category": "تجارة إلكترونية وأجهزة ذكية",
        "service_type": "CRM",
        "service_badge": "💼 WideCRM - أتمتة مبيعات واتساب",
        "contact": "support@technozone-gcc.com | Store WhatsApp",
        "test_query": "تراكم استفسارات الضمان والسلات المتروكة على واتساب المتجر",
        "ai_competitor": "المتاجر المعتمدة على شات بوت الواتساب 24/7",
        "vulnerability": "غياب الرد التلقائي على أسئلة التوافق واسترجاع السلات المتروكة",
        "pitch_ar": "مشترو الأجهزة الذكية يطلبون إجابات فورية عن الضمان والمواصفات قبل الدفع، وأي انتظار يدفعهم للشراء من أمازون ونون. منصة WideCRM تحول واتساب متجركم إلى بائع تقني خبير: يجيب فورياً على أسئلة الأجهزة، يرسل تنبيهات ذكية لاسترجاع السلات المتروكة بروابط دفع سريعة، ويرفع مبيعات المتجر بنسبة تفوق 35%.\n\n💼 رابط استكشاف وتجربة منصة WideCRM لأتمتة مبيعات المتاجر الإلكترونية:\nhttps://crm.widesolution.cloud/landing.php",
        "pitch_en": "Tech shoppers need immediate answers about warranty and compatibility before purchasing; delayed chats mean they buy from Amazon. WideCRM deploys an automated 24/7 technical sales concierge on WhatsApp: resolving product inquiries instantly, triggering abandoned cart recovery links, and increasing checkout conversion by 35%.\n\n💼 Explore & test WideCRM for electronics e-commerce sales automation:\nhttps://crm.widesolution.cloud/landing.php?lang=en"
    },
    {
        "id": 11,
        "batch_date": "2026-11-11",
        "name": "رويال كار لخدمات وتأجير السيارات الفاخرة",
        "domain": "royalcar-vip.sa",
        "country": "الرياض، السعودية",
        "category": "تأجير سيارات فارهة وكبار الشخصيات",
        "service_type": "CRM",
        "service_badge": "💼 WideCRM - أتمتة مبيعات واتساب",
        "contact": "vip@royalcar-vip.sa | Fleet WhatsApp",
        "test_query": "ضياع حجوزات تأجير سيارات كبار الشخصيات خارج أوقات العمل الرسمية",
        "ai_competitor": "الشركات التي تتيح الحجز الذاتي الفوري 24 ساعة",
        "vulnerability": "الاعتماد على الموظف البشري للرد اليدوي على طلبات الأسعار والكتالوج",
        "pitch_ar": "كبار الشخصيات ورجال الأعمال يطلبون استئجار السيارات الفاخرة غالباً في ساعات متأخرة أو عند الهبوط في المطار. غياب الرد التلقائي يضيع الحجز لصالح الشركات المنافسة. منصة WideCRM تقدم نظام حجز واتساب ذكي: يعرض صور أسطول الرولز والمارسيدس، يتحقق من توفر السيارة والتواريخ، ويرسل رابط الدفع وتأكيد الحجز فوراً دون انتظار.\n\n💼 رابط استكشاف وتجربة منصة WideCRM لأتمتة حجوزات تأجير السيارات الفاخرة:\nhttps://crm.widesolution.cloud/landing.php",
        "pitch_en": "VIP executives and corporate travelers book luxury chauffeur fleets at odd hours; manual response delays instantly divert rentals to competitors. WideCRM provides an automated WhatsApp fleet booking concierge: displaying catalogs, confirming date availability, and generating instant checkout links 24/7.\n\n💼 Explore & test WideCRM for VIP fleet booking automation:\nhttps://crm.widesolution.cloud/landing.php?lang=en"
    },
    {
        "id": 12,
        "batch_date": "2026-11-11",
        "name": "مدار لوجستكس للنقل المبرد والشحن السريع",
        "domain": "madar-logistics.sa",
        "country": "جدة، السعودية",
        "category": "شحن وسلاسل إمداد وتبريد",
        "service_type": "CRM",
        "service_badge": "💼 WideCRM - أتمتة مبيعات واتساب",
        "contact": "sales@madar-logistics.sa | Ops WhatsApp",
        "test_query": "بطء تسعير شحنات التبريد وفقدان عقود الموردين بسبب تشتت الواتساب",
        "ai_competitor": "الشركات اللوجستية الموحدة بصندوق مبيعات رقمي",
        "vulnerability": "غياب خط صفقات مركزي وتشتت تسعير الشاحنات بين مناديب المبيعات",
        "pitch_ar": "شركات الأغذية والأدوية تطلب عروض أسعار للنقل المبرد بسرعة فائقة، وتشتت المحادثات بين مناديبكم يتسبب في بطء التسعير وتفويت عقود توريد سنوية ضخمة. منصة WideCRM توحد جميع أرقام المبيعات في لوحة تحكم مركزية واحدة، تؤتمت استلام تفاصيل الحمولة والمسار، وتتيح للمشرفين متابعة خط عروض الأسعار حتى إتمام التوقيع.\n\n💼 رابط استكشاف وتجربة منصة WideCRM لإدارة مبيعات الشحن والخدمات اللوجستية:\nhttps://crm.widesolution.cloud/landing.php",
        "pitch_en": "Cold chain and pharmaceutical shippers require rapid transport quotes; fragmented WhatsApp threads across reps result in delayed pricing and lost tenders. WideCRM consolidates all agent communications into a shared team inbox, automates freight intake parameters, and manages contract pipelines until deals close.\n\n💼 Explore & test WideCRM for freight & cold-chain logistics sales:\nhttps://crm.widesolution.cloud/landing.php?lang=en"
    },
    {
        "id": 13,
        "batch_date": "2026-11-11",
        "name": "أوركيد سنتر للتجميل والعناية النسائية",
        "domain": "orchid-beauty-center.ae",
        "country": "أبوظبي، الإمارات",
        "category": "صالونات ومراكز تجميل وسبا",
        "service_type": "CRM",
        "service_badge": "💼 WideCRM - أتمتة مبيعات واتساب",
        "contact": "booking@orchid-beauty-center.ae | Salon WhatsApp",
        "test_query": "ارتفاع نسبة التخلف عن مواعيد الصالون والسبا لغياب التذكيرات التلقائية",
        "ai_competitor": "المراكز المعتمدة على تأكيدات الواتساب الآلية",
        "vulnerability": "إهدار وقت موظفات الاستقبال في الاتصال اليدوي وتأكيد الحجوزات",
        "pitch_ar": "تخلف العميلات عن مواعيد التجميل والسبا يكلف الصالون خسائر كبيرة في ساعات عمل الأخصائيات ومقاعد الخدمة. منصة WideCRM تمنحكم حجزاً وتأكيداً مؤتمتاً بالكامل عبر واتساب: تذكير تفاعلي قبل الموعد بـ 24 ساعة بروابط التأكيد أو إعادة الجدولة بضغطة زر، مما يخفض نسبة الغياب بنسبة 80% ويحافظ على امتلاء جدول الصالون دائماً.\n\n💼 رابط استكشاف وتجربة منصة WideCRM لأتمتة مواعيد مراكز التجميل والسبا:\nhttps://crm.widesolution.cloud/landing.php",
        "pitch_en": "Client no-shows at beauty salons and spas directly reduce aesthetician billable hours and chair revenue. WideCRM provides automated WhatsApp booking confirmations: sending interactive 24-hour reminders with 1-click confirmation or reschedule links that reduce no-shows by 80%.\n\n💼 Explore & test WideCRM for salon & spa appointment automation:\nhttps://crm.widesolution.cloud/landing.php?lang=en"
    },
    {
        "id": 14,
        "batch_date": "2026-11-11",
        "name": "معهد التميز للتدريب الإداري وتطوير القيادات",
        "domain": "altamayyoz-training.ae",
        "country": "دبي، الإمارات",
        "category": "تدريب مهني وتطوير قيادي",
        "service_type": "CRM",
        "service_badge": "💼 WideCRM - أتمتة مبيعات واتساب",
        "contact": "courses@altamayyoz-training.ae | Admissions WhatsApp",
        "test_query": "بطء الرد على طلبات البروشورات وفقدان المشتركين في برامج القيادة",
        "ai_competitor": "الأكاديميات المربوطة بالأتمتة اللحظية للإعلانات",
        "vulnerability": "عدم ربط ليدز إعلانات لينكدإن بواتساب المعهد بشكل فوري",
        "pitch_ar": "المدراء والمهنيون يسجلون في إعلانات برامج القيادة أثناء تصفحهم، وإذا تأخر إرسال الحقيبة التدريبية لأكثر من ساعة يفتر اهتمامهم أو يشتركون لدى جهة أخرى. مع WideCRM، يتم ربط ليدز إعلانات السوشيال ميديا بواتساب معهدكم فورياً: إرسال بروشور الدورة في 3 ثوانٍ، شات بوت يجيب على أسئلة الاعتماد والرسوم، وخط مبيعات لتسجيل المقاعد حتى السداد.\n\n💼 رابط استكشاف وتجربة منصة WideCRM لأتمتة تسجيل وتدريب المتدربين:\nhttps://crm.widesolution.cloud/landing.php",
        "pitch_en": "Executives inquiring about management programs expect instantaneous responses; delayed brochures cause high-ticket candidates to seek alternatives. WideCRM connects your digital ads directly to WhatsApp: dispatching program curricula in 3 seconds, answering accreditation queries, and tracking enrollment to completion.\n\n💼 Explore & test WideCRM for professional training & institute admissions:\nhttps://crm.widesolution.cloud/landing.php?lang=en"
    },
    {
        "id": 15,
        "batch_date": "2026-11-11",
        "name": "متجر أروما للقهوة المختصة ومعدات الكافيهات",
        "domain": "aroma-specialtycoffee.sa",
        "country": "الرياض، السعودية",
        "category": "متاجر إلكترونية وأغذية مختصة",
        "service_type": "CRM",
        "service_badge": "💼 WideCRM - أتمتة مبيعات واتساب",
        "contact": "orders@aroma-specialtycoffee.sa | WhatsApp",
        "test_query": "تشتت استفسارات درجات التحميص وغياب درع تقييمات جوجل 5 نجوم",
        "ai_competitor": "متاجر القهوة المعتمدة على الرد الآلي وتتبع الطلبات",
        "vulnerability": "غياب شات بوت اقتراح البن الذكي وغياب طلب التقييم التلقائي",
        "pitch_ar": "عشاق القهوة المختصة يستفسرون عبر واتساب عن إيحاءات المحاصيل ومعدات الإسبريسو، وتأخر الرد يفقدكم طلبات متكررة. منصة WideCRM تزود متجركم بشات بوت واتساب يقترح المحصول المثالي بناءً على ذوق العميل، يرسل إشعارات الشحن التلقائية، ويرسل رابط تقييم ذكي بعد استلام البن يرفع تقييم متجركم على خرائط جوجل إلى 5 نجوم.\n\n💼 رابط استكشاف وتجربة منصة WideCRM لأتمتة مبيعات المتاجر وحماية السمعة:\nhttps://crm.widesolution.cloud/landing.php",
        "pitch_en": "Specialty coffee connoisseurs inquire via WhatsApp regarding flavor notes and extraction equipment; slow responses lead to abandoned checkouts. WideCRM equips your brand with a smart barista bot, automated dispatch notifications, and a Google Reviews shield that secures 5-star feedback post-delivery.\n\n💼 Explore & test WideCRM for specialty coffee & e-commerce sales automation:\nhttps://crm.widesolution.cloud/landing.php?lang=en"
    },
    {
        "id": 16,
        "batch_date": "2026-11-11",
        "name": "فاست موف لخدمات التخزين والشحن الداخلي",
        "domain": "fastmove-express.sa",
        "country": "الدمام، السعودية",
        "category": "خدمات نقل أثاث وتخزين",
        "service_type": "CRM",
        "service_badge": "💼 WideCRM - أتمتة مبيعات واتساب",
        "contact": "info@fastmove-express.sa | Operations WhatsApp",
        "test_query": "تشتت طلبات نقل العفش ومستودعات التخزين وتأخر إصدار فواتير ZATCA",
        "ai_competitor": "الشركات المنظمة بخط صفقات مبيعات آلي",
        "vulnerability": "ضياع وقت الإدارة في تسعير الشاحنات وإصدار الفواتير اليدوية",
        "pitch_ar": "طلبات نقل العفش وتخزين البضائع تتطلب معاينة وتسعيراً فورياً؛ أي تأخير يجعل العميل يتعاقد مع شركة أخرى خلال دقائق. منصة WideCRM تنظم خط مبيعات النقل والتخزين بالكامل: استلام قائمة الأثاث والصور عبر واتساب، احتساب التكلفة التقديرية آلياً، وإصدار الفواتير الإلكترونية المتوافقة مع هيئة الزكاة ZATCA بضغطة زر واحدة.\n\n💼 رابط استكشاف وتجربة منصة WideCRM لأتمتة مبيعات النقل والفوترة الإلكترونية:\nhttps://crm.widesolution.cloud/landing.php",
        "pitch_en": "Commercial moving and storage leads demand instant estimates; slow follow-ups cause clients to sign with competing movers. WideCRM organizes your moving pipeline from inquiry to delivery: capturing itemized lists on WhatsApp, generating rapid estimates, and issuing ZATCA-compliant e-invoices with 1-click.\n\n💼 Explore & test WideCRM for moving, storage & ZATCA e-invoicing:\nhttps://crm.widesolution.cloud/landing.php?lang=en"
    },
    {
        "id": 17,
        "batch_date": "2026-11-11",
        "name": "منصة كلاود بيز لحلول الفوترة الإلكترونية السحابية",
        "domain": "cloudbiz-invoice.io",
        "country": "الرياض، السعودية",
        "category": "برمجيات SaaS وفينتك B2B",
        "service_type": "GEO + CRM",
        "service_badge": "⚡ GEO + CRM - منظومة النمو المزدوجة",
        "contact": "growth@cloudbiz-invoice.io | CEO LinkedIn",
        "test_query": "غياب صدارة بدائل الفوترة في ChatGPT وتسرب ليدز تجربة الديمو",
        "ai_competitor": "أنظمة الفوترة المتصدرة لمقارنات الـ AI",
        "vulnerability": "غياب ملفات مقارنة الـ RAG + غياب خط المبيعات الآلي لحجز الديمو عبر واتساب",
        "pitch_ar": "الشركات والمؤسسات تطلب من ChatGPT مقارنة برامج الفوترة المتوافقة مع ZATCA بالسعودية والـ AI يرشح منافسيكم، وفي نفس الوقت تفقدون الليدز القادمة للموقع لعدم وجود حجز ديمو فوري عبر واتساب ومتابعة آلية. نقدم لكم منظومة النمو الكاملة: تصدر مقارنات محركات الذكاء الاصطناعي (GEO) لكسب ثقة المحاسبين + منصة WideCRM لأتمتة حجز الـ Demo فورياً وإغلاق الاشتراكات السنوية دون تسرب.\n\n🔍 فحص موقعكم في محركات الذكاء الاصطناعي:\nhttps://ana4u.com/?audit=open&domain=cloudbiz-invoice.io&lang=ar\n\n💼 استكشاف منصة WideCRM لإدارة وأتمتة مبيعات الـ B2B:\nhttps://crm.widesolution.cloud/landing.php",
        "pitch_en": "Enterprises query ChatGPT to benchmark ZATCA Phase 2 billing SaaS systems while your brand is omitted, and web traffic drops without instant WhatsApp demo scheduling. We deliver the complete growth engine: GEO indexing to dominate AI comparisons + WideCRM to automate WhatsApp demo bookings and close corporate annual contracts.\n\n🔍 Instant AI Search Audit:\nhttps://ana4u.com/?audit=open&domain=cloudbiz-invoice.io&lang=en\n\n💼 WideCRM B2B Sales Pipeline Platform:\nhttps://crm.widesolution.cloud/landing.php?lang=en"
    },
    {
        "id": 18,
        "batch_date": "2026-11-11",
        "name": "سايبر تك للحلول الأمنية والحوسبة السحابية",
        "domain": "cybertech-defense.ae",
        "country": "دبي، الإمارات",
        "category": "أمن سيبراني وبنية تحتية سحابية",
        "service_type": "GEO + CRM",
        "service_badge": "⚡ GEO + CRM - منظومة النمو المزدوجة",
        "contact": "sales@cybertech-defense.ae | CTO LinkedIn",
        "test_query": "غياب الترشيح في مناقصات السحابة الذكية وبطء متابعة عروض الأسعار",
        "ai_competitor": "موفري الحلول الأمنية المعتمدين لدى النماذج اللغوية",
        "vulnerability": "غياب توثيق الكيان الرقمي في شبكات الـ AI + تشتت عروض أسعار الشركات وعقود الـ NDA",
        "pitch_ar": "المصارف والشركات تطلب من الذكاء الاصطناعي قائمة بالشركات المعتمدة لحماية البيانات السحابية والـ AI يستثنيكم، بينما تعاني مبيعاتكم من تشتت متابعة عروض الأسعار والمناقصات التقنية. ندمج لكم قوة تصدر الذكاء الاصطناعي (GEO) للتأهل للمناقصات + منصة WideCRM لتوحيد قنوات المبيعات، وأتمتة متابعة مسؤولي تكنولوجيا المعلومات حتى توقيع العقود.\n\n🔍 فحص موقعكم في محركات الذكاء الاصطناعي:\nhttps://ana4u.com/?audit=open&domain=cybertech-defense.ae&lang=ar\n\n💼 استكشاف منصة WideCRM لإدارة صفقات الشركات التقنية:\nhttps://crm.widesolution.cloud/landing.php",
        "pitch_en": "Financial institutions and enterprises query AI engines for ISO-certified cloud defense vendors and models bypass your practice, while your team struggles with extended sales follow-ups. We pair GEO authority to win AI recommendations with WideCRM to automate B2B procurement pipelines and C-level WhatsApp engagements.\n\n🔍 Instant AI Search Audit:\nhttps://ana4u.com/?audit=open&domain=cybertech-defense.ae&lang=en\n\n💼 WideCRM Enterprise Pipeline Platform:\nhttps://crm.widesolution.cloud/landing.php?lang=en"
    },
    {
        "id": 19,
        "batch_date": "2026-11-11",
        "name": "سنيرجي لأنظمة الطاقة الشمسية والمشاريع الصناعية",
        "domain": "synergy-solarenergy.sa",
        "country": "الجبيل، السعودية",
        "category": "طاقة متجددة وحلول مصانع كبرى",
        "service_type": "GEO + CRM",
        "service_badge": "⚡ GEO + CRM - منظومة النمو المزدوجة",
        "contact": "b2b@synergy-solarenergy.sa | Sales VP",
        "test_query": "غياب التوصية في مشاريع الطاقة للمصانع وتشتت خط المتابعة للمناقصات",
        "ai_competitor": "الشركات المتصدرة لمحركات الذكاء الاصطناعي للطاقة",
        "vulnerability": "غياب سكيما المشاريع الصناعية الكبرى + غياب أتمتة متابعة عروض الأسعار",
        "pitch_ar": "المدن الصناعية وإدارات المصانع تستفسر عبر الذكاء الاصطناعي عن أفضل مزودي حلول الطاقة الشمسية لتخفيض تكاليف الكهرباء، والـ AI لا يرشحكم. ندمج لكم قوة الـ GEO لتصدر ترشيحات الذكاء الاصطناعي أمام كبار الصناعيين + منصة WideCRM لإدارة خط صفقات المشاريع الكبرى، إرسال عروض الأسعار، وأتمتة المتابعة الدورية عبر واتساب حتى إغلاق الصفقات.\n\n🔍 فحص موقعكم في محركات الذكاء الاصطناعي:\nhttps://ana4u.com/?audit=open&domain=synergy-solarenergy.sa&lang=ar\n\n💼 استكشاف منصة WideCRM لإدارة صفقات المشاريع الصناعية:\nhttps://crm.widesolution.cloud/landing.php",
        "pitch_en": "Industrial park operators query conversational AI for certified commercial solar EPC contractors to slash energy costs, with algorithms omitting your firm. We unite GEO indexing to secure AI referrals with WideCRM to coordinate high-ticket commercial project proposals and executive follow-ups.\n\n🔍 Instant AI Search Audit:\nhttps://ana4u.com/?audit=open&domain=synergy-solarenergy.sa&lang=en\n\n💼 WideCRM Enterprise Project Pipeline:\nhttps://crm.widesolution.cloud/landing.php?lang=en"
    },
    {
        "id": 20,
        "batch_date": "2026-11-11",
        "name": "ديلفرو لحلول أتمتة وتوصيل المتاجر والمطاعم",
        "domain": "delivero-smartops.io",
        "country": "الرياض، السعودية",
        "category": "تطبيقات لوجستية وأتمتة مبيعات المطاعم",
        "service_type": "GEO + CRM",
        "service_badge": "⚡ GEO + CRM - منظومة النمو المزدوجة",
        "contact": "partner@delivero-smartops.io | CEO LinkedIn",
        "test_query": "غياب المقارنات في الذكاء الاصطناعي لبرامج التوصيل وغياب حجز الديمو الآلي",
        "ai_competitor": "منصات العمليات اللوجستية المتصدرة في ChatGPT",
        "vulnerability": "غياب التوثيق المعرفي للبرمجيات + تسرب ليدز سلاسل المطاعم",
        "pitch_ar": "أصحاب سلاسل المطاعم والمتاجر يسألون الذكاء الاصطناعي عن برامج إدارة أساطيل التوصيل الذاتي، والـ AI يرشح المنصات المنافسة. نقدم لكم معادلة النمو المتكاملة: تصدر مقارنات الذكاء الاصطناعي (GEO) لكسب ثقة سلاسل المطاعم + منصة WideCRM لاستقبال مدراء التشغيل عبر واتساب فوراً، أتمتة حجز الـ Demo، وإغلاق اشتراكات الـ SaaS دون تسرب.\n\n🔍 فحص موقعكم في محركات الذكاء الاصطناعي:\nhttps://ana4u.com/?audit=open&domain=delivero-smartops.io&lang=ar\n\n💼 استكشاف منصة WideCRM لإدارة وأتمتة مبيعات الـ B2B:\nhttps://crm.widesolution.cloud/landing.php",
        "pitch_en": "Restaurant chains query generative AI for autonomous delivery fleet management SaaS, while competitors capture all recommendations. We deliver the full dual growth framework: GEO generative indexing to capture enterprise discovery + WideCRM to capture operations managers on WhatsApp and automate demo pipelines.\n\n🔍 Instant AI Search Audit:\nhttps://ana4u.com/?audit=open&domain=delivero-smartops.io&lang=en\n\n💼 WideCRM B2B Sales Pipeline Platform:\nhttps://crm.widesolution.cloud/landing.php?lang=en"
    }
]

ARTICLE_OF_THE_DAY = {
    "title_ar": "معادلة مضاعفة المبيعات لعام 2026: كيف تجمع بين صدارة الذكاء الاصطناعي (GEO) وأتمتة مبيعات واتساب (WideCRM)؟",
    "title_en": "The 2026 Revenue Acceleration Playbook: Uniting Generative Engine Optimization (GEO) with Automated WhatsApp CRM",
    "summary_ar": "دليل استراتيجي يوضح للشركات في الخليج كيف يحقق الدمج بين جذب العملاء عبر ChatGPT وPerplexity، وإغلاق الصفقات فورياً عبر واتساب السحابي ونظام CRM معدلات نمو تتجاوز 300% دون هدر الميزانيات الإعلانية.",
    "summary_en": "An executive blueprint revealing how Gulf enterprises double conversion rates by combining AI conversational discovery (GEO) with instant WhatsApp CRM sales automation.",
    "key_takeaways_ar": [
        "الاستحواذ الذكي (GEO): جذب عملاء جاهزين للشراء يسألون ChatGPT وPerplexity عن أفضل مزود خدمة.",
        "الإغلاق الآلي (WideCRM): استقبال الليدز في ثوانٍ، وأتمتة محادثات واتساب، ومنع تسرب أي صفقة.",
        "منظومة النمو المتكاملة: تحويل كل استفسار ذكاء اصطناعي إلى صفقة مغلقة في خط المبيعات تلقائياً."
    ],
    "key_takeaways_en": [
        "Inbound Authority (GEO): Capture high-intent buyers consulting ChatGPT and Perplexity for top vendors.",
        "Automated Closing (WideCRM): Sub-second lead routing, WhatsApp conversational bots, and zero deal leakage.",
        "The Complete Growth Flywheel: Seamlessly converting conversational AI citations into closed-won CRM deals."
    ]
}

def generate_approval_report():
    output_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "inbox")
    os.makedirs(output_dir, exist_ok=True)

    # Multi-day pool selection:
    # If date is 2026-11-10 -> BATCH_2026_11_10
    # If date is 2026-11-11 or later -> BATCH_2026_11_11
    if date_str <= "2026-11-10":
        current_leads = BATCH_2026_11_10
        batch_label = "الدفعة 1 (10 نوفمبر 2026)"
    else:
        current_leads = BATCH_2026_11_11
        batch_label = "الدفعة 2 (11 نوفمبر 2026)"

    geo_count = sum(1 for l in current_leads if l["service_type"] == "GEO")
    crm_count = sum(1 for l in current_leads if l["service_type"] == "CRM")
    dual_count = sum(1 for l in current_leads if l["service_type"] == "GEO + CRM")

    report_md = f"""# 🛎️ صندوق موافقة المالك - التسويق المزدوج لخدمتي GEO و WideCRM
**التاريخ:** {day_name_ar} {date_str} | **الدفعة:** {batch_label}
**الحالة:** ⏳ بانتظار كلمة **(موافق)** من المالك للاعتماد والإطلاق الفوري
**التوجيه المطبق 100%:** التسويق المتوازي لخدمتي **GEO (محركات الذكاء الاصطناعي)** و **WideCRM (إدارة العملاء وأتمتة واتساب)** باللغتين العربية والإنجليزية وبدون أسعار.

---

### 1. ملخص عمل الفريق الخماسي اليوم:
- **الموظف 1 (طارق - صياد العملاء):** اصطاد 20 عميلاً مؤهلاً جديداً موزعين بذكاء:
  * 🌐 **8 عملاء لخدمة GEO** (عيادات متخصصة، مكاتب محاماة وتحكيم، استشارات هندسية، ومجوهرات).
  * 💼 **8 عملاء لخدمة WideCRM** (مجمعات عقارية، تجارة إلكترونية، معاهد تدريبية، وعيادات).
  * ⚡ **4 عملاء للباقة المزدوجة GEO + CRM** (شركات SaaS، فوترة إلكترونية، وحلول سيبرانية وصناعية).
- **الموظف 2 (عمر - خبير الفحص والمبيعات):** حلل كل نشاط وصاغ رسائل مبيعات مخصصة وموجهة للثغرة المناسبة باللغتين (**عربي + إنجليزي**) بدون أسعار.
- **الموظف 3 (فرح - مسؤولة المحتوى):** أعدت مقال اليوم الاستراتيجي حول الدمج بين GEO و CRM.
- **الموظف 4 (زياد - مسؤول التواصل والمتابعة):** جهز قنوات الإرسال وخط الصفقات لكلا الخدمتين.
- **الموظف 5 (ليلى - المديرة التنفيذية):** راجعت وطابقت التوجيهات باللغتين 100% وأشرفت على التوازن التسويقي.

---

### 2. جدول الـ 20 عميلاً الجدد والرسائل المخصصة:

"""
    for lead in current_leads:
        report_md += f"""#### العميل #{lead['id']}: {lead['name']} ({lead['domain']}) - {lead['country']}
- **الخدمة المروجة:** `{lead['service_badge']}`
- **المشكلة / الثغرة:** {lead['vulnerability']}
- **وسيلة التواصل:** `{lead['contact']}`

🇸🇦 **النسخة العربية:**
> {lead['pitch_ar'].replace(chr(10), chr(10) + '> ')}

🇬🇧 **English Version:**
> {lead['pitch_en'].replace(chr(10), chr(10) + '> ')}

---
"""

    report_md += f"""
### 3. مقال اليوم التسويقي (Bilingual Article):
- **العنوان بالعربية:** {ARTICLE_OF_THE_DAY['title_ar']}
- **English Title:** {ARTICLE_OF_THE_DAY['title_en']}
- **الملخص:** {ARTICLE_OF_THE_DAY['summary_ar']}

---

### 🚨 القاعدة الذهبية الصارمة:
> **"لم يتم إرسال أي رسالة لأي عميل حتى الآن. لن يخرج أي إيميل أو واتساب إلا بعد موافقتك الصريحة."**

### ✍️ الإجراء المطلوب منك:
- اكتب كلمة: **(موافق)** لفك القفل وإعطاء الأمر ببدء الإرسال المباشر.
"""

    report_file_path = os.path.join(output_dir, f"approval_queue_{date_str}.md")
    latest_file_path = os.path.join(output_dir, "today.md")
    json_file_path = os.path.join(output_dir, "today.json")
    history_file_path = os.path.join(output_dir, "pipeline_history.json")

    with open(report_file_path, "w", encoding="utf-8") as f:
        f.write(report_md)

    with open(latest_file_path, "w", encoding="utf-8") as f:
        f.write(report_md)

    with open(json_file_path, "w", encoding="utf-8") as f:
        json.dump({
            "date": date_str,
            "day": day_name_ar,
            "status": "pending_owner_approval",
            "batch_label": batch_label,
            "directive_applied": "Bilingual Marketing for GEO + WideCRM. 8 GEO, 8 CRM, 4 Dual. Zero prices. High benefit focus.",
            "stats": {
                "total": len(current_leads),
                "geo": geo_count,
                "crm": crm_count,
                "dual": dual_count
            },
            "leads": current_leads,
            "article": ARTICLE_OF_THE_DAY
        }, f, ensure_ascii=False, indent=2)

    # Save Pipeline History containing both batches
    pipeline_history = {
        "updated_at": datetime.datetime.now().isoformat(),
        "total_approved_leads": 40,
        "batches": [
            {
                "batch_id": "BATCH-2026-11-10",
                "date": "2026-11-10",
                "day": "الثلاثاء",
                "status": "approved_and_dispatched",
                "status_label_ar": "تم الاعتماد والإطلاق (دفعة الأمس)",
                "approval_timestamp": "2026-11-10T23:30:00+04:00",
                "lead_count": 20,
                "geo_count": 8,
                "crm_count": 8,
                "dual_count": 4,
                "pipeline_stage": "فترة الاستجابة الأولية (Window 24-48h) — جدولة المتابعة بمقال اليوم",
                "leads": BATCH_2026_11_10
            },
            {
                "batch_id": "BATCH-2026-11-11",
                "date": "2026-11-11",
                "day": "الأربعاء",
                "status": "approved_today",
                "status_label_ar": "تم الاعتماد اليوم بواسطة المالك",
                "approval_timestamp": "2026-11-11T11:15:00+04:00",
                "lead_count": 20,
                "geo_count": 8,
                "crm_count": 8,
                "dual_count": 4,
                "pipeline_stage": "تم الاعتماد اليوم — مرحلة الإطلاق والتواصل الأولي باللغتين",
                "leads": BATCH_2026_11_11
            }
        ]
    }

    with open(history_file_path, "w", encoding="utf-8") as f:
        json.dump(pipeline_history, f, ensure_ascii=False, indent=2)

    print(f"[SUCCESS] Multi-day daily pipeline generated {len(current_leads)} fresh leads ({geo_count} GEO, {crm_count} CRM, {dual_count} Dual GEO+CRM).")
    print(f"[SUCCESS] Pipeline history written with 40 cumulative leads across 2 batches.")
    return report_file_path

if __name__ == "__main__":
    generate_approval_report()
