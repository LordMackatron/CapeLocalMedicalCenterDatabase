populate_physician_table = """
insert into Physicians values
(206378, "Karl Peters", "Cardiologist", "146-57-1583"),
(277965, "Andal Vinesh", "General Surgeon", "639-86-2749"),
(199652, "Folake Olunloyo", "Obstetrician and Gynecologist", "128-78-6358"),
(300968, "Jerome Steinberg", "Pain Specialist", "500-94-5228"),
(277637, "Alice Payne", "Neurologist", "329-82-1136"),
(249675, "Rebecca Cohen", "Gastrologist", "215-96-7800"),
(273658, "Frederick Olson", "Endocrinologist", "421-75-9995");
"""

populate_department_table = """
insert into Departments values
("OBGYN465", "Obstetrics and Gynecology", 199652),
("NEUR786", "Neurology", 277637),
("PAIN568", "Pain Medicine", 300968),
("CAR8752", "Cardiology", 206378),
("SUR4245", "General Surgery", 277965);
"""

populate_patient_table = """
insert into Patients values
("452-77-9656", "Steven Jacobs", "1542 N. Water St., Cape Girardeau, MO 63701", "573-504-9225", "964528994", 249675),
("488-34-7331", "William Bragg", "133 Clark St., Cape Girardeau, MO 63701", "573-213-0056", "YYC1785655", 206378),
("502-61-7535", "Susan Miller", "752 W. Adams St., Jackson, MO 63755", "573-762-8558", "D1786855858", 277965),
("486-42-5541", "Kevin Stone", "2418 Masters Dr., Cape Girardeau, MO 63701", "573-425-6855", "11865245662", 277637),
("352-89-4111", "Apple Turner", "626 RedBud Cir., Cape Girardeau, MO 63701", "517-422-6739", "YY7166555523", 199652),
("942-25-3442", "Jason Leigh", "1115 S. Ellis St., Cape Girardeau, MO 63703", "323-885-1405", "BC4781585651", 277965),
("500-15-1545", "Butch Van Winkle", "901 Hackberry St. Apt. 114, Cape Girardeau, MO 63703", "636-452-0205", "179600515200", 300968),
("456-52-8124", "John Debussy", "1411 1st St. West, Scott City, MO 63780", "573-662-1114", "4565252629051", 300968),
("497-12-3652", "Martha Kellogg", "4298 Bloomfield Rd., Cape Girardeau, MO 63701", "573-725-3663", "PV51880505055", 206378),
("653-41-4156", "Aimee Friday", "982 Greek Dr. Suite 722, Cape Girardeau, MO 63701", "720-736-5552", "TC18565158126", 199652),
("499-35-7898", "Willie West", "374 Edgewood Rd., Cape Girardeau, MO 63703", "573-635-4468", "005548926505", 249675),
("502-74-9558", "Robert Lector", "1118 W. Mt Dr., Cape Girardeau, MO 63701", "573-425-7962", "715655226220", 249675),
("245-45-9832", "Kaylee Brinks", "3113 Wisteria Dr., Cape Girardeau, MO 63701", "573-425-4741", "UY5185155", 273658),
("452-85-6660", "Shaira Buchanan", "982 Greek Dr. Suite 426, Cape Girardeau, MO 63701", "573-762-7793", "75415156858", 199652),
("478-78-5678", "Molly O'Grady", "214 11th St. E Scott City, MO 63780", "573-662-7474", "KK15198522413", 277637),
("500-89-2845", "Olivia McEntire", "1720 Whitener St., Cape Girardeau, MO 63701", "573-422-8626", "UV1156551515", 300968),
("487-45-9885", "Otha Gooding", "3514 Old Hopper Rd., Cape Girardeau, MO 63701", "573-725-0012", "L55686115615", 273658),
("488-12-6345", "Arthur Whiteneck", "710 Amanda St., Jackson, MO 63755", "573-462-6650", "72526565662", 273658),
("398-46-7659", "Michael LandingHawk", "1513 Bessie St., Cape Girardeau, MO 63701", "314-785-4112", "YY55868155005", 277965),
("497-42-8652", "Destiny Saunders", "1307 Cousin St., Cape Girardeau, MO 63703", "573-224-2286", "THVF666699614", 199652);
"""

populate_nurse_table = """
insert into Nurses values
(198453, "Thelma Rose", "Charge Nurse", True, "486-14-9887"),
(245169, "David Sterling", "Operating Room Nurse", True,"214-66-4422"),
(229654, "Petra Hadzic", "Registered Nurse", True,"501-37-6347"),
(261985, "Pamela Vorhees", "Labor and Delivery Nurse", True,"357-45-3210"),
(249983, "Sally Rider", "Certified Nursing Assistant", False,"497-51-8436"),
(254352, "Guy Jenkins", "Certified Nursing Assistant", False,"488-12-1375"),
(227856, "Esperonza Jeminez", "Registered Nurse", True,"784-33-7133"),
(241656, "Ayana Hailu", "Cardiovascular Nurse", True,"142-87-4566"),
(216584, "Yvonne Brown", "Licensed Practical Nurse (LPN)",False,"502-75-1612"),
(203654, "Aquilah Yates", "Medical Surgical Nurse", True,"486-15-7586");
"""

populate_appointment_table = """
insert into Appointments values
(24021912, "942-25-3442", 203654, 277965, "2024-04-10 13:30:00", "2024-04-10 16:00:00", 214),
(24021913, "500-15-1545", 229654, 300968, "2024-04-10 09:00:00", "2024-04-10 10:30:00", 205),
(24021914, "499-35-7898", 216584, 249675, "2024-04-10 10:30:00", "2024-04-10 12:00:00", 301),
(24022001, "500-89-2845", 227856, 300968, "2024-04-10 09:30:00", "2024-04-10 11:30:00", 511),
(24022002, "488-34-7331", 241656, 206378, "2024-04-10 10:00:00", "2024-04-10 11:30:00", 200),
(24022003, "653-41-4156", 261985, 199652, "2024-04-10 09:00:00", "2024-04-14 10:30:00", 504),
(24040808, "502-74-9558", 254352, 249675, "2024-04-10 07:30:00", "2024-04-10 11:30:00", 421),
(24022009, "478-78-5678", 198423, 277637, "2024-04-10 11:00:00", "2024-04-10 12:00:00", 213),
(24022105, "497-42-8652", 261985, 199652, "2024-04-10 13:00:00", "2024-04-10 14:30:00", 215),
(24022203, "452-85-6660", 227856, 199652, "2024-04-10 10:30:00", "2024-04-10 12:30:00", 502),
(24022205, "456-52-8124", 254352, 300968, "2024-04-10 08:30:00", "2024-04-10 10:30:00", 607),
(24022301, "487-45-9885", 198453, 273658, "2024-04-10 11:30:00", "2024-04-10 12:30:00", 210),
(24022601, "502-61-7535", 245169, 277965, "2024-04-10 15:30:00", "2024-04-10 16:30:00", 208),
(24022604, "352-89-4111", 227856, 199652, "2024-04-10 06:00:00", "2024-04-10 11:30:00", 105),
(24022605, "488-12-6345", 229654, 273658, "2024-04-10 13:00:00", "2024-04-10 14:00:00", 204),
(24041001, "245-45-9832", 229654, 273658, "2024-04-10 08:30:00", "2024-04-14 10:30:00", 501),
(24040805, "497-12-3652", 241656, 206378, "2024-04-10 10:30:00", "2024-04-10 13:30:00", 303),
(24022703, "398-46-7659", 245169, 277965, "2024-04-10 13:30:00", "2024-04-10 19:00:00", 106),
(24022802, "486-42-5541", 227856, 277637, "2024-04-10 14:30:00", "2024-04-10 16:00:00", 608),
(24040902, "452-77-9656", 227856, 249675, "2024-04-10 09:30:00", "2024-04-10 12:00:00", 302);
"""

populate_procedure_table = """
insert into Procedures values
(248, "Cardiac Stress Test", 3500),
(249, "Cardiac Catheter", 5000 ),
(250, "Cardiac Bypass Surgery", 12000),
(345, "Pap Smear", 750),
(346, "Pregnancy Test", 150),
(348, "Labor and Delivery", 80000),
(076, "Pain Management", 500),
(385, "Cholecystectomy", 100000),
(436, "MRI Test", 700),
(451, "Stroke Treatment", 75000);
"""
