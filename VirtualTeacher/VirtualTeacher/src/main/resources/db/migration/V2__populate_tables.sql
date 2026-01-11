/*======================== INSERT ROLES===============================*/

INSERT INTO roles (ROLE) values ('Student');
INSERT INTO roles (ROLE) values ('Teacher');
INSERT INTO roles (ROLE) values ('Admin');

/*======================== INSERT TOPICS===============================*/

INSERT INTO topics (topic) values ('Physics');
INSERT INTO topics (topic) values ('Chemistry');
INSERT INTO topics (topic) values ('English');

/*======================== INSERT USERS===============================*/

INSERT INTO users(email, password, first_name, last_name, role_id, picture_url)
VALUES 	('student1@example.com', 'Stud@001', 'Aarav', 'Mehta', 1, 'n/a'),
			('student2@example.com', 'Stud@002', 'Isha', 'Kapoor', 1, 'n/a'),
			('student3@example.com', 'Stud@003', 'Kunal', 'Singh', 1, 'n/a'),
			('student4@example.com', 'Stud@004', 'Neha', 'Sharma', 1, 'n/a'),
			('student5@example.com', 'Stud@005', 'Josh', 'Patel', 1, 'n/a'),
			('student6@example.com', 'Stud@006', 'Simran', 'Kaur', 1, 'n/a'),
			('student7@example.com', 'Stud@007', 'Aditya', 'Mishra', 1, 'n/a'),
			('student8@example.com', 'Stud@008', 'Pooja', 'Chopra', 1, 'n/a'),
			('student9@example.com', 'Stud@009', 'Sahil', 'Reddy', 1, 'n/a'),
			('student10@example.com', 'Stud@010', 'Tanya', 'Joshi', 1, 'n/a'),
			('niket.verma@gmail.com', 'Niket@123', 'Niket', 'Verma', 2, 'n/a'),
			('rishi.raj@gmail.com', 'Rishi@123', 'Rishi', 'Raj', 2, 'n/a'),
			('nilmani.tiwari@gmail.com', 'Nil@123', 'Nilmani', 'Tiwari', 2, 'n/a'),
			('ravi.patel@gmail.com', 'Ravi@123', 'Ravikant', 'Patel', 2, 'n/a'),
			('subhakrpatra@gmail.com', 'Subh@2004', 'Subhranshu', 'Patra', 3, 'n/a');

/*======================== INSERT COURSES===============================*/
INSERT INTO courses (title, topic_id, start_date, creator_id, is_published, passing_grade)
VALUES ('Electrostatics', 1, '2025-04-02', 11, true, 7),
       ('Current Electricity', 1, '2025-05-01', 11, true, 7),
       ('Magnetism', 1, '2025-06-01', 11, true, 8),
       ('Electromagnetic Induction and Alternating Current', 1, '2025-06-20', 11, true, 8),
       ('Optics', 1, '2025-08-15', 11, true, 18);

INSERT INTO courses (title, topic_id, start_date, creator_id, is_published, passing_grade)
VALUES ('Solutions', 2, '2025-04-02', 12, true, 5),
       ('Electrochemistry', 2, '2025-04-25', 12, true, 5),
       ('d and f Block Elements', 2, '2025-06-15', 12, true, 7),
       ('Coordination Compounds', 2, '2025-07-10', 12, true, 7),
       ('Organic Chemistry', 2, '2025-09-01', 12, true, 7);

INSERT INTO courses (title, topic_id, start_date, creator_id, is_published, passing_grade)
VALUES ('Essay Writing', 3, '2025-04-02', 13, true, 5);

/*======================== INSERT LECTURES===============================*/

INSERT INTO lectures (title, video_url, assignment_url, course_id) 
VALUES
('Electrostatics- One Shot', 'https://www.youtube.com/embed/StwUNDxdw2c', 'n/a', 1),
('Current Electricity - One Shot', 'https://www.youtube.com/embed/JY24andAvME', 'n/a', 2),
('Magnetism - One Shot', 'https://www.youtube.com/embed/I4kB3onwjpw', 'n/a', 3),
('Electromagnetic Induction', 'https://www.youtube.com/embed/_WXExQ4E-po', 'n/a', 4),
('Ray Optics - One Shot', 'https://www.youtube.com/embed/5M53eu3UI3U', 'n/a', 5),
('Wave Optics - One Shot', 'https://www.youtube.com/embed/_YLOncF58MM', 'n/a', 5),
('Solutions - One Shot', 'https://www.youtube.com/embed/ghwt-84cymQ', 'n/a', 6),
('Electrochemistry - One Shot', 'https://www.youtube.com/embed/rewf5tsVEAU', 'n/a', 7),
('D & F Block - One Shot', 'https://www.youtube.com/embed/iHfWGaYhFp4', 'n/a', 8),
('Coordination Compounds', 'https://www.youtube.com/embed/CdtXe_6xouI', 'n/a', 9),
('Coordination Compunds - One Shot', 'https://www.youtube.com/embed/aGghmxSz-qI', 'n/a', 9),
('Haloalkanes and Haloarnes', 'https://www.youtube.com/embed/cB9sbMu6R04', 'n/a', 10),
('Alcohols, Phenols & Ethers', 'https://www.youtube.com/embed/JBGnunZzCUM', 'n/a', 10),
('Aldehydes, Ketones & Carboxylic Acids', 'https://www.youtube.com/embed/LUhUM_Vw4Oo', 'n/a', 10),
('Amines', 'https://www.youtube.com/embed/OBqFtHYhSYM', 'n/a', 10),
('BioMolecules', 'https://www.youtube.com/embed/ZzSHpxjH6Kg', 'n/a', 10);

INSERT INTO lectures (title, video_url, assignment_url, course_id) 
VALUES
('How to prepare for essay writing?', 'https://www.youtube.com/embed/mlHFNbI2jyE?si=7-R-6Blt_YyVV3Sv', 'n/a', 11),
('Art of Effective Essay Writing', 'https://www.youtube.com/embed/I7IudDbRVWU?si=pSEWY4Vf23u4q4c3', 'n/a', 11),
('Essay Paper Discussion - Drishti IAS', 'https://www.youtube.com/embed/Mhyz9KdQWmU?si=LB804ZDdrdG5LUjB', 'n/a', 11);

/*======================== INSERT LECTURE_DESCRIPTION===============================*/

INSERT INTO lecture_description (lecture_id, description)
VALUES 	(1, 'Covers all important concepts of Electrostatics in a single session, including Coulomb’s law, electric field, and potential.'),
			(2, 'Detailed lecture on Current Electricity focusing on Ohm’s law, resistivity, and circuit problems.'),
			(3, 'Explains Magnetism concepts such as Biot-Savart law, Ampere’s law, and magnetic materials.'),
			(4, 'Lecture on Electromagnetic Induction covering Faraday’s laws and Lenz’s law with applications.'),
			(5, 'Ray Optics crash course including reflection, refraction, lenses, and optical instruments.'),
			(6, 'Wave Optics lecture covering interference, diffraction, and polarization.'),
			(7, 'Covers properties of Solutions, including concentration terms, colligative properties, and Raoult’s law.'),
			(8, 'Electrochemistry one-shot session explaining electrochemical cells, Nernst equation, and batteries.'),
			(9, 'Lecture on D & F block elements with their properties, reactions, and applications.'),
			(10, 'Introduction to Coordination Compounds including nomenclature, bonding, and isomerism.'),
			(11, 'One-shot lecture summarizing all key topics in Coordination Compounds.'),
			(12, 'Explains Haloalkanes and Haloarenes, their reactions, and mechanism concepts.'),
			(13, 'Covers Alcohols, Phenols, and Ethers with structures, reactions, and uses.'),
			(14, 'Detailed lecture on Aldehydes, Ketones, and Carboxylic acids with important reactions.'),
			(15, 'Amines chapter one-shot covering classification, preparation, and reactions.'),
			(16, 'Biomolecules lecture introducing carbohydrates, proteins, nucleic acids, and vitamins.'),
			(17, 'This lecture guides learners through the essential steps of essay preparation, including brainstorming, outlining, and organizing ideas. It emphasizes understanding the topic, structuring thoughts clearly, and planning before writing to ensure a well-developed essay.'),
			(18, 'This session focuses on techniques to make essays impactful and engaging. It covers crafting strong introductions, maintaining coherence across paragraphs, and concluding with clarity. Learners will also explore tips for improving style, vocabulary, and overall presentation.'),
			(19, 'In this lecture, learners gain insights into essay writing in a competitive exam context. The discussion analyzes past essay topics, highlights common pitfalls, and demonstrates strategies used by toppers. It provides practical guidance on how to approach essay papers with confidence.');

/*======================== INSERT COURSE_DESCRIPTION===============================*/

INSERT INTO course_description (course_id, description)
VALUES   (1, 'Explains the basics of electric charges, fields, Coulomb’s law, Gauss’s theorem, dipole moments, and electric potential.'),
			(2, 'Focuses on electric current, Ohm’s Law, resistivity, EMF, internal resistance, Kirchoff’s Laws, Wheatstone bridge, and potentiometers.'),
			(3, 'Covers Biot-Savart law, Ampere’s Circuital Law, Lorentz force, torque on current loops, galvanometers, and the magnetic behavior of materials.'),
			(4, 'Introduces electromagnetic induction, Lenz’s law, inductance, mutual induction, and the functioning of AC generators and transformers.'),
			(5, 'Covers ray and wave optics, reflection, refraction, lens formulas, and wave phenomena like interference and diffraction.'),
			(6, 'Focuses on properties of solutions, colligative properties, and calculations of molecular masses. Includes Raoult’s Law, osmotic pressure, and van’t Hoff factor.'),
			(7, 'Covers electrochemical and galvanic cells, electrode potentials, Nernst equation, and applications in batteries and corrosion protection.'),
			(8, 'Explains properties and reactions of d- and f-block elements, lanthanides and actinides, and their electronic configurations and chemical behavior.'),
			(9, 'Covers structures, isomerism, and reactions of coordination compounds. Includes crystal field theory and ligand types.'),
			(10, 'Explores nomenclature, preparation, and reactions of haloalkanes and haloarenes including nucleophilic substitution, Covers alcohols, phenols, and ethers including methods of preparation, physical and chemical properties, and important reactions, Deals with the properties and reactions of aldehydes, ketones, and carboxylic acids, including nucleophilic addition and oxidation-reduction reactions, Includes structure, classification, and reactions of amines, diazonium salts, and nitro compounds with emphasis on basicity and substitution, Introduces biomolecules like carbohydrates, proteins, nucleic acids, vitamins, and enzymes with their structure and biological importance. '),
			(11, 'This course helps learners develop strong essay writing skills by focusing on structure, clarity, and expression. It covers techniques for crafting engaging introductions, well-organized body paragraphs, and impactful conclusions. Students will practice different types of essays—narrative, descriptive, expository, and argumentative—while improving grammar, vocabulary, and coherence. By the end, learners will be able to present ideas logically and persuasively in written form.');

/*========================INSERT COURSE_USER===============================*/
INSERT INTO course_user (course_id, user_id, ongoing)
VALUES (1, 1, true),
       (4, 1, true),
       (7, 1, true);
       
/*========================INSERT dummy test_results===============================*/  
INSERT INTO test_results 
(user_id, exam, subject, score, correct, wrong, not_attempted, total_questions, start_time, end_time, time_taken)
VALUES
-- Student 1 (JEE)
(1, 'JEE', 'Physics', 72, 18, 7, 0, 25, '2025-09-01 09:00:00', '2025-09-01 09:25:00', 1500),
(1, 'JEE', 'Physics', 70, 17, 8, 0, 25, '2025-09-01 10:00:00', '2025-09-01 10:27:00', 1620),
(1, 'JEE', 'Physics', 75, 19, 6, 0, 25, '2025-09-02 08:45:00', '2025-09-02 09:10:00', 1500),
(1, 'JEE', 'Physics', 68, 16, 9, 0, 25, '2025-09-03 11:00:00', '2025-09-03 11:28:00', 1680),
(1, 'JEE', 'Physics', 74, 18, 7, 0, 25, '2025-09-04 09:15:00', '2025-09-04 09:40:00', 1500),

(1, 'JEE', 'Chemistry', 68, 17, 8, 0, 25, '2025-09-02 10:00:00', '2025-09-02 10:27:00', 1620),
(1, 'JEE', 'Chemistry', 70, 18, 7, 0, 25, '2025-09-03 09:30:00', '2025-09-03 09:56:00', 1560),
(1, 'JEE', 'Chemistry', 65, 16, 9, 0, 25, '2025-09-04 08:50:00', '2025-09-04 09:20:00', 1800),
(1, 'JEE', 'Chemistry', 72, 18, 7, 0, 25, '2025-09-05 11:00:00', '2025-09-05 11:22:00', 1320),
(1, 'JEE', 'Chemistry', 66, 16, 9, 0, 25, '2025-09-06 10:15:00', '2025-09-06 10:41:00', 1560),

(1, 'JEE', 'Mathematics', 60, 15, 10, 0, 25, '2025-09-03 08:30:00', '2025-09-03 08:58:00', 1680),
(1, 'JEE', 'Mathematics', 64, 16, 9, 0, 25, '2025-09-04 09:00:00', '2025-09-04 09:27:00', 1620),
(1, 'JEE', 'Mathematics', 58, 14, 11, 0, 25, '2025-09-05 08:45:00', '2025-09-05 09:12:00', 1620),
(1, 'JEE', 'Mathematics', 62, 15, 10, 0, 25, '2025-09-06 10:00:00', '2025-09-06 10:29:00', 1740),
(1, 'JEE', 'Mathematics', 66, 17, 8, 0, 25, '2025-09-07 09:30:00', '2025-09-07 09:55:00', 1500),

(1, 'JEE', 'All subject', 204, 50, 27, 0, 75, '2025-09-01 09:00:00', '2025-09-01 10:27:00', 3120),
(1, 'JEE', 'All subject', 204, 51, 27, 0, 75, '2025-09-02 08:45:00', '2025-09-02 10:20:00', 3300),
(1, 'JEE', 'All subject', 201, 46, 30, 0, 75, '2025-09-03 08:30:00', '2025-09-03 11:28:00', 3360),
(1, 'JEE', 'All subject', 208, 49, 28, 0, 75, '2025-09-04 08:50:00', '2025-09-04 09:40:00', 3060),
(1, 'JEE', 'All subject', 212, 51, 26, 0, 75, '2025-09-05 08:45:00', '2025-09-05 11:22:00', 2940),
(1, 'JEE', 'All subject', 210, 52, 23, 0, 75, '2025-09-08 09:00:00', '2025-09-08 10:28:00', 5100),
(1, 'JEE', 'All subject', 202, 49, 26, 0, 75, '2025-09-09 08:45:00', '2025-09-09 10:15:00', 4800),
(1, 'JEE', 'All subject', 215, 53, 22, 0, 75, '2025-09-10 09:30:00', '2025-09-10 11:00:00', 5400),
(1, 'JEE', 'All subject', 198, 47, 28, 0, 75, '2025-09-11 10:00:00', '2025-09-11 11:25:00', 4500),
(1, 'JEE', 'All subject', 220, 54, 21, 0, 75, '2025-09-12 09:15:00', '2025-09-12 10:40:00', 5100),

-- Student 2 (NEET)
-- NEET Physics
(2, 'NEET', 'Physics', 150, 37, 8, 0, 45, '2025-09-01 11:00:00', '2025-09-01 11:42:00', 2520),
(2, 'NEET', 'Physics', 145, 36, 9, 0, 45, '2025-09-02 10:15:00', '2025-09-02 11:00:00', 2700),
(2, 'NEET', 'Physics', 155, 38, 7, 0, 45, '2025-09-03 09:30:00', '2025-09-03 10:10:00', 2400),
(2, 'NEET', 'Physics', 148, 36, 9, 0, 45, '2025-09-04 12:00:00', '2025-09-04 12:43:00', 2580),
(2, 'NEET', 'Physics', 152, 38, 7, 0, 45, '2025-09-05 14:20:00', '2025-09-05 15:02:00', 2520),

-- NEET Chemistry
(2, 'NEET', 'Chemistry', 140, 35, 10, 0, 45, '2025-09-02 09:45:00', '2025-09-02 10:28:00', 2580),
(2, 'NEET', 'Chemistry', 142, 36, 9, 0, 45, '2025-09-03 11:10:00', '2025-09-03 11:52:00', 2520),
(2, 'NEET', 'Chemistry', 138, 34, 11, 0, 45, '2025-09-04 08:30:00', '2025-09-04 09:14:00', 2640),
(2, 'NEET', 'Chemistry', 145, 36, 9, 0, 45, '2025-09-05 13:00:00', '2025-09-05 13:45:00', 2700),
(2, 'NEET', 'Chemistry', 136, 33, 12, 0, 45, '2025-09-06 10:20:00', '2025-09-06 11:05:00', 2700),

-- NEET Biology
(2, 'NEET', 'Biology', 160, 40, 5, 0, 45, '2025-09-03 15:10:00', '2025-09-03 15:58:00', 2880),
(2, 'NEET', 'Biology', 162, 41, 4, 0, 45, '2025-09-04 09:00:00', '2025-09-04 09:46:00', 2760),
(2, 'NEET', 'Biology', 158, 39, 6, 0, 45, '2025-09-05 16:30:00', '2025-09-05 17:20:00', 3000),
(2, 'NEET', 'Biology', 164, 41, 4, 0, 45, '2025-09-06 11:15:00', '2025-09-06 12:00:00', 2700),
(2, 'NEET', 'Biology', 155, 38, 7, 0, 45, '2025-09-07 14:10:00', '2025-09-07 14:56:00', 2760),

(2, 'NEET', 'All subject', 450, 112, 23, 45, 180, '2025-09-01 11:00:00', '2025-09-03 15:58:00', 7920),
(2, 'NEET', 'All subject', 449, 113, 22, 45, 180, '2025-09-02 09:45:00', '2025-09-04 09:46:00', 8040),
(2, 'NEET', 'All subject', 451, 111, 24, 45, 180, '2025-09-03 09:30:00', '2025-09-05 17:20:00', 8040),
(2, 'NEET', 'All subject', 457, 113, 22, 45, 180, '2025-09-04 08:30:00', '2025-09-06 12:00:00', 7980),
(2, 'NEET', 'All subject', 443, 109, 26, 45, 180, '2025-09-05 13:00:00', '2025-09-07 14:56:00', 8460),
(2, 'NEET', 'All subject', 455, 114, 21, 45, 180, '2025-09-08 09:00:00', '2025-09-08 12:00:00', 7800),
(2, 'NEET', 'All subject', 462, 116, 19, 45, 180, '2025-09-09 10:15:00', '2025-09-09 13:15:00', 8100),
(2, 'NEET', 'All subject', 448, 111, 24, 45, 180, '2025-09-10 08:30:00', '2025-09-10 11:30:00', 7800),
(2, 'NEET', 'All subject', 470, 118, 17, 45, 180, '2025-09-11 11:00:00', '2025-09-11 14:00:00', 8400),
(2, 'NEET', 'All subject', 452, 113, 22, 45, 180, '2025-09-12 09:45:00', '2025-09-12 12:40:00', 8400),

-- Student 3 (JEE)
(3, 'JEE', 'Physics', 76, 19, 6, 0, 25, '2025-09-01 14:00:00', '2025-09-01 14:28:00', 1680),
(3, 'JEE', 'Chemistry', 64, 16, 9, 0, 25, '2025-09-02 13:00:00', '2025-09-02 13:27:00', 1620),
(3, 'JEE', 'Mathematics', 52, 13, 12, 0, 25, '2025-09-03 16:30:00', '2025-09-03 16:58:00', 1680),

-- Student 4 (NEET)
(4, 'NEET', 'Physics', 138, 34, 11, 0, 45, '2025-09-01 08:00:00', '2025-09-01 08:42:00', 2520),
(4, 'NEET', 'Chemistry', 128, 32, 13, 0, 45, '2025-09-02 10:15:00', '2025-09-02 10:59:00', 2640),
(4, 'NEET', 'Biology', 148, 37, 8, 0, 45, '2025-09-03 11:30:00', '2025-09-03 12:14:00', 2640),

-- Student 5 (JEE)
(5, 'JEE', 'Physics', 80, 20, 5, 0, 25, '2025-09-01 09:20:00', '2025-09-01 09:48:00', 1680),
(5, 'JEE', 'Chemistry', 60, 15, 10, 0, 25, '2025-09-02 14:00:00', '2025-09-02 14:27:00', 1620),
(5, 'JEE', 'Mathematics', 72, 18, 7, 0, 25, '2025-09-03 15:00:00', '2025-09-03 15:28:00', 1680),

-- Student 6 (NEET)
(6, 'NEET', 'Physics', 142, 35, 10, 0, 45, '2025-09-01 08:30:00', '2025-09-01 09:12:00', 2520),
(6, 'NEET', 'Chemistry', 132, 33, 12, 0, 45, '2025-09-02 11:00:00', '2025-09-02 11:44:00', 2640),
(6, 'NEET', 'Biology', 158, 39, 6, 0, 45, '2025-09-03 12:30:00', '2025-09-03 13:16:00', 2760),

-- Student 7 (JEE)
(7, 'JEE', 'Physics', 68, 17, 8, 0, 25, '2025-09-01 10:00:00', '2025-09-01 10:28:00', 1680),
(7, 'JEE', 'Chemistry', 72, 18, 7, 0, 25, '2025-09-02 12:30:00', '2025-09-02 12:58:00', 1680),
(7, 'JEE', 'Mathematics', 64, 16, 9, 0, 25, '2025-09-03 14:15:00', '2025-09-03 14:43:00', 1680),

-- Student 8 (NEET)
(8, 'NEET', 'Physics', 145, 36, 9, 0, 45, '2025-09-01 09:45:00', '2025-09-01 10:27:00', 2520),
(8, 'NEET', 'Chemistry', 135, 34, 11, 0, 45, '2025-09-02 10:20:00', '2025-09-02 11:04:00', 2640),
(8, 'NEET', 'Biology', 162, 41, 4, 0, 45, '2025-09-03 16:00:00', '2025-09-03 16:46:00', 2760),

-- Student 9 (JEE)
(9, 'JEE', 'Physics', 74, 19, 6, 0, 25, '2025-09-01 08:40:00', '2025-09-01 09:08:00', 1680),
(9, 'JEE', 'Chemistry', 70, 17, 8, 0, 25, '2025-09-02 11:40:00', '2025-09-02 12:08:00', 1680),
(9, 'JEE', 'Mathematics', 66, 16, 9, 0, 25, '2025-09-03 15:10:00', '2025-09-03 15:38:00', 1680),

-- Student 10 (NEET)
(10, 'NEET', 'Physics', 140, 35, 10, 0, 45, '2025-09-01 09:10:00', '2025-09-01 09:52:00', 2520),
(10, 'NEET', 'Chemistry', 130, 32, 13, 0, 45, '2025-09-02 10:40:00', '2025-09-02 11:24:00', 2640),
(10, 'NEET', 'Biology', 155, 38, 7, 0, 45, '2025-09-03 13:30:00', '2025-09-03 14:16:00', 2760);
