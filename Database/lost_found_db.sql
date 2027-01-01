CREATE DATABASE  IF NOT EXISTS `lost_found_db` /*!40100 DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci */ /*!80016 DEFAULT ENCRYPTION='N' */;
USE `lost_found_db`;
-- MySQL dump 10.13  Distrib 8.0.46, for Win64 (x86_64)
--
-- Host: localhost    Database: lost_found_db
-- ------------------------------------------------------
-- Server version	8.0.46

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `claim`
--

DROP TABLE IF EXISTS `claim`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `claim` (
  `claim_id` int NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `item_id` int NOT NULL,
  `verified_by_user_id` int DEFAULT NULL,
  `claim_date` datetime DEFAULT CURRENT_TIMESTAMP,
  `claim_description` text,
  `claim_status` varchar(20) DEFAULT 'pending',
  PRIMARY KEY (`claim_id`),
  KEY `user_id` (`user_id`),
  KEY `item_id` (`item_id`),
  KEY `verified_by_user_id` (`verified_by_user_id`),
  CONSTRAINT `claim_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `user` (`user_id`),
  CONSTRAINT `claim_ibfk_2` FOREIGN KEY (`item_id`) REFERENCES `item` (`item_id`),
  CONSTRAINT `claim_ibfk_3` FOREIGN KEY (`verified_by_user_id`) REFERENCES `user` (`user_id`)
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `claim`
--

LOCK TABLES `claim` WRITE;
/*!40000 ALTER TABLE `claim` DISABLE KEYS */;
INSERT INTO `claim` VALUES (1,14,2,4,'2026-12-21 14:35:22','Black wallet containing college ID.','approved'),(2,15,3,4,'2026-12-22 09:18:47','Diamond Purple watch.','approved'),(3,13,5,4,'2026-12-24 11:35:29','Dark Blue color bag with flower kitchen.','approved'),(4,11,8,4,'2026-12-25 09:10:24','Sports Still Bottle.','approved');
/*!40000 ALTER TABLE `claim` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `item`
--

DROP TABLE IF EXISTS `item`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `item` (
  `item_id` int NOT NULL AUTO_INCREMENT,
  `user_id` int DEFAULT NULL,
  `type` varchar(10) DEFAULT NULL,
  `name` varchar(100) DEFAULT NULL,
  `category` varchar(50) DEFAULT NULL,
  `description` varchar(255) DEFAULT NULL,
  `location` varchar(100) DEFAULT NULL,
  `date` date DEFAULT NULL,
  `image` longtext,
  `latitude` decimal(10,7) DEFAULT NULL,
  `longitude` decimal(10,7) DEFAULT NULL,
  `status` varchar(20) DEFAULT 'Pending',
  PRIMARY KEY (`item_id`),
  KEY `user_id` (`user_id`),
  CONSTRAINT `item_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `user` (`user_id`)
) ENGINE=InnoDB AUTO_INCREMENT=9 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `item`
--

LOCK TABLES `item` WRITE;
/*!40000 ALTER TABLE `item` DISABLE KEYS */;
INSERT INTO `item` VALUES (1,14,'lost','Black Wallet','Wallet','Black wallet containing college ID.','Library','2026-12-18','wallet1.jpg',18.5045511,73.8175750,'Returned'),(2,15,'found','Black Wallet','Wallet','Black wallet found near the library.','Library','2026-12-19','wallet1.jpg',18.5043730,73.8172817,'Returned'),(3,10,'found','Watch','Electronics','Purple Diamond Watch.','Ground','2026-12-20','watch.jpeg',18.5042102,73.8171476,'Returned'),(4,15,'lost','Watch','Electronics','Diamond Purple watch.','Ground','2026-12-19','watch.jpeg',18.5042442,73.8171476,'Returned'),(5,12,'found','College Bag','Bag','Dark Blue Bag','classroom','2026-12-22','bag3.jpg',18.5041246,73.8169715,'Returned'),(6,13,'lost','College Bag','Bag','Dark Blue Bag with flower kitchen.','classroom','2026-12-21','bag3.jpg',18.5041161,73.8169715,'Returned'),(7,11,'lost','Bottle','Other','Sports Still Bottle.','Ground','2026-12-22','bottle.jpeg',18.5040780,73.8175499,'Returned'),(8,10,'found','Bottle','Other','Still Bottle.','Ground','2026-12-23','bottle.jpeg',18.5040678,73.8174909,'Returned');
/*!40000 ALTER TABLE `item` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `item_matches`
--

DROP TABLE IF EXISTS `item_matches`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `item_matches` (
  `match_id` int NOT NULL AUTO_INCREMENT,
  `lost_item_id` int NOT NULL,
  `found_item_id` int NOT NULL,
  `match_date` date DEFAULT (curdate()),
  `match_status` varchar(20) DEFAULT 'suggested',
  PRIMARY KEY (`match_id`),
  KEY `lost_item_id` (`lost_item_id`),
  KEY `found_item_id` (`found_item_id`),
  CONSTRAINT `item_matches_ibfk_1` FOREIGN KEY (`lost_item_id`) REFERENCES `item` (`item_id`),
  CONSTRAINT `item_matches_ibfk_2` FOREIGN KEY (`found_item_id`) REFERENCES `item` (`item_id`)
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `item_matches`
--

LOCK TABLES `item_matches` WRITE;
/*!40000 ALTER TABLE `item_matches` DISABLE KEYS */;
INSERT INTO `item_matches` VALUES (1,1,2,'2026-12-20','confirmed'),(2,4,3,'2026-12-21','confirmed'),(3,6,5,'2026-12-23','confirmed'),(4,7,8,'2026-12-24','confirmed');
/*!40000 ALTER TABLE `item_matches` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `item_status_history`
--

DROP TABLE IF EXISTS `item_status_history`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `item_status_history` (
  `history_id` int NOT NULL AUTO_INCREMENT,
  `item_id` int NOT NULL,
  `old_status` varchar(50) DEFAULT NULL,
  `new_status` varchar(50) NOT NULL,
  `updated_by_user_id` int DEFAULT NULL,
  `updated_at` datetime DEFAULT CURRENT_TIMESTAMP,
  `remarks` text,
  PRIMARY KEY (`history_id`),
  KEY `item_id` (`item_id`),
  KEY `updated_by_user_id` (`updated_by_user_id`),
  CONSTRAINT `item_status_history_ibfk_1` FOREIGN KEY (`item_id`) REFERENCES `item` (`item_id`),
  CONSTRAINT `item_status_history_ibfk_2` FOREIGN KEY (`updated_by_user_id`) REFERENCES `user` (`user_id`)
) ENGINE=InnoDB AUTO_INCREMENT=17 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `item_status_history`
--

LOCK TABLES `item_status_history` WRITE;
/*!40000 ALTER TABLE `item_status_history` DISABLE KEYS */;
INSERT INTO `item_status_history` VALUES (1,1,'Pending','Matched',4,'2026-12-20 15:42:18','Item match confirmed by admin'),(2,2,'Pending','Matched',4,'2026-12-20 15:42:18','Item match confirmed by admin'),(3,2,'Matched','Returned',4,'2026-12-21 17:05:29','Claim approved by admin'),(4,1,'Matched','Returned',4,'2026-12-21 17:05:29','Related claim approved by admin'),(5,4,'Pending','Matched',4,'2026-12-21 13:26:45','Item match confirmed by admin'),(6,3,'Pending','Matched',4,'2026-12-21 13:26:45','Item match confirmed by admin'),(7,3,'Matched','Returned',4,'2026-12-22 18:39:42','Claim approved by admin'),(8,4,'Matched','Returned',4,'2026-12-22 18:39:42','Related claim approved by admin'),(9,6,'Pending','Matched',4,'2026-12-23 16:24:38','Item match confirmed by admin'),(10,5,'Pending','Matched',4,'2026-12-23 16:24:38','Item match confirmed by admin'),(11,5,'Matched','Returned',4,'2026-12-24 14:32:51','Claim approved by admin'),(12,6,'Matched','Returned',4,'2026-12-24 14:32:51','Related claim approved by admin'),(13,7,'Pending','Matched',4,'2026-12-24 15:27:49','Item match confirmed by admin'),(14,8,'Pending','Matched',4,'2026-12-24 15:27:49','Item match confirmed by admin'),(15,8,'Matched','Returned',4,'2026-12-25 12:16:08','Item handover completed by admin'),(16,7,'Matched','Returned',4,'2026-12-25 12:16:08','Related item handover completed by admin');
/*!40000 ALTER TABLE `item_status_history` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `notification`
--

DROP TABLE IF EXISTS `notification`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `notification` (
  `notification_id` int NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `sender_id` int DEFAULT NULL,
  `message` text NOT NULL,
  `created_at` datetime DEFAULT CURRENT_TIMESTAMP,
  `is_read` tinyint(1) DEFAULT '0',
  PRIMARY KEY (`notification_id`),
  KEY `user_id` (`user_id`),
  KEY `sender_id` (`sender_id`),
  CONSTRAINT `notification_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `user` (`user_id`),
  CONSTRAINT `notification_ibfk_2` FOREIGN KEY (`sender_id`) REFERENCES `user` (`user_id`)
) ENGINE=InnoDB AUTO_INCREMENT=22 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `notification`
--

LOCK TABLES `notification` WRITE;
/*!40000 ALTER TABLE `notification` DISABLE KEYS */;
INSERT INTO `notification` VALUES (1,4,14,'A student has reported a new Lost Item. Please check the reports.','2026-12-18 14:25:36',1),(2,4,15,'A student has reported a new Found Item. Please check the reports.','2026-12-19 11:42:18',1),(3,4,14,'New claim submitted. Please check pending claims.','2026-12-21 16:18:45',1),(4,14,4,'Your claim has been approved. Please collect your item.','2026-12-21 17:05:29',0),(5,4,10,'A student has reported a new Found Item. Please check the reports.','2026-12-20 12:36:51',1),(6,4,15,'A student has reported a new Lost Item. Please check the reports.','2026-12-19 15:48:23',1),(7,4,15,'New claim submitted. Please check pending claims.','2026-12-22 10:27:14',1),(8,15,4,'Your claim has been approved. Please collect your item.','2026-12-22 18:39:42',1),(9,4,12,'A student has reported a new Found Item. Please check the reports.','2026-12-22 09:35:17',1),(10,4,13,'A student has reported a new Lost Item. Please check the reports.','2026-12-21 13:52:46',1),(11,13,4,'A match for your lost item \'College Bag\' has been confirmed by admin. Please check your Matches page.','2026-12-23 16:24:38',1),(12,12,4,'A match for your found item \'College Bag\' has been confirmed by admin. Please check your Matches page.','2026-12-23 16:24:38',0),(13,4,13,'New claim submitted. Please check pending claims.','2026-12-24 11:46:29',1),(14,13,4,'Your claim has been approved. Please collect your item.','2026-12-24 14:32:51',0),(15,4,11,'A student has reported a new Lost Item. Please check the reports.','2026-12-22 17:18:34',1),(16,4,10,'A student has reported a new Found Item. Please check the reports.','2026-12-23 10:43:26',1),(17,11,4,'A match for your lost item \'Bottle\' has been confirmed by admin. Please check your Matches page.','2026-12-24 15:27:49',1),(18,10,4,'A match for your found item \'Bottle\' has been confirmed by admin. Please check your Matches page.','2026-12-24 15:27:49',0),(19,4,11,'New claim submitted. Please check pending claims.','2026-12-25 09:16:35',1),(20,11,4,'Your claim has been approved. Please wait for the admin to complete the item handover.','2026-12-25 11:38:52',1),(21,11,4,'Your item handover has been completed. Your item is now marked as Returned.','2026-12-25 12:16:08',1);
/*!40000 ALTER TABLE `notification` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `qr_code`
--

DROP TABLE IF EXISTS `qr_code`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `qr_code` (
  `qr_id` int NOT NULL AUTO_INCREMENT,
  `item_id` int NOT NULL,
  `qr_value` varchar(500) NOT NULL,
  `generated_at` datetime DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`qr_id`),
  UNIQUE KEY `item_id` (`item_id`),
  CONSTRAINT `qr_code_ibfk_1` FOREIGN KEY (`item_id`) REFERENCES `item` (`item_id`) ON DELETE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=9 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `qr_code`
--

LOCK TABLES `qr_code` WRITE;
/*!40000 ALTER TABLE `qr_code` DISABLE KEYS */;
INSERT INTO `qr_code` VALUES (1,1,'http://127.0.0.1:5500/FrontEnd/ItemDetail.html?id=1&type=lost','2026-12-19 10:15:00'),(2,2,'http://127.0.0.1:5500/FrontEnd/ItemDetail.html?id=2&type=found','2026-12-19 11:20:00'),(3,3,'http://127.0.0.1:5500/FrontEnd/ItemDetail.html?id=3&type=found','2026-12-20 12:30:00'),(4,4,'http://127.0.0.1:5500/FrontEnd/ItemDetail.html?id=4&type=lost','2026-12-20 13:15:00'),(5,5,'http://127.0.0.1:5500/FrontEnd/ItemDetail.html?id=5&type=found','2026-12-22 14:20:00'),(6,6,'http://127.0.0.1:5500/FrontEnd/ItemDetail.html?id=6&type=lost','2026-12-22 15:10:00'),(7,7,'http://127.0.0.1:5500/FrontEnd/ItemDetail.html?id=7&type=lost','2026-12-23 09:30:00'),(8,8,'http://127.0.0.1:5500/FrontEnd/ItemDetail.html?id=8&type=found','2026-12-23 10:45:00');
/*!40000 ALTER TABLE `qr_code` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `user`
--

DROP TABLE IF EXISTS `user`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `user` (
  `user_id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(30) DEFAULT NULL,
  `email` varchar(30) DEFAULT NULL,
  `password` varchar(255) DEFAULT NULL,
  `phone` varchar(10) DEFAULT NULL,
  `role` varchar(15) DEFAULT 'User',
  `class` varchar(15) DEFAULT NULL,
  `division` varchar(10) DEFAULT NULL,
  `rno` varchar(15) DEFAULT NULL,
  `created_at` datetime DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`user_id`),
  UNIQUE KEY `email` (`email`)
) ENGINE=InnoDB AUTO_INCREMENT=17 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `user`
--

LOCK TABLES `user` WRITE;
/*!40000 ALTER TABLE `user` DISABLE KEYS */;
INSERT INTO `user` VALUES (1,'Priya Sharma','priya@gmail.com','12345','9876543210','student','SY MCA','A','45','2026-12-10 14:35:22'),(2,'Krish Patil','krish10@gmail.com','12345','6745903367','student','MCA','A','1601024','2026-12-11 09:18:47'),(3,'Jiya Sharma','jiya@gmail.com','1234','6773243265','student','BCA','A','1242543','2026-12-12 16:42:13'),(4,'Admin','admin@imcc.edu','admin123','9999999999','admin','-','-','0','2026-12-13 11:07:56'),(5,'sangram Gaikwad','sangram@gmail.com','scrypt:32768:8:1$a14RiFrRNOJ8LAtu$cd8bfb791bdd071d37f23721835d389c187c57d4d5fcf1d5d8723fadcf0a83cb43912c655cbb0b58e8178e03badbc0caa61752566672100293c706f36e62481a','8793427663','student','BCA','A','2601043','2026-12-14 19:25:34'),(6,'Rahul Patil','rahul11@gmail.com','Rahul@1234','7843272366','student','MCA','A','2601042','2026-12-16 13:52:19'),(7,'Riya Sharma','riya10@gmail.com','4321','6724788378','student','MBA','B','5628831','2026-12-16 08:41:36'),(8,'Shree  Chavan','shree11@gmail.com','1234','7834893489','student','MBA','C','4232443','2026-12-16 17:29:05'),(9,'Dev Shinde','dev@gmail.com','1234','3678623387','student','MBA','B','4542422','2026-12-16 10:16:48'),(10,'Karan Shinde','karan@gmail.com','1122','7845994589','student','MCA','A','6783424','2026-12-16 20:05:27'),(11,'Ira Patil','ira@gmail.com','3344','6783477980','student','MBA','B','7886786','2026-12-17 15:38:42'),(12,'Priya Patil','priya10@gmail.com','Priya_123','7388326656','student','MCA','B','7822312','2026-12-17 09:54:16'),(13,'Jui Patil','jui10@gmail.com','Jui@1234','5467787357','student','MBA','A','4567873','2026-12-17 18:21:53'),(14,'Aditi Patil','aditi@gmail.com','Aditi@123','3422657699','student','BCA','A','2345330','2026-12-17 12:46:09'),(15,'Sneha Joshi','sneha@gmail.com','Sneha@123','5674753387','student','MBA','A','7754753','2026-12-18 16:13:31'),(16,'Pooja Sharma','pooja@gmail.com','Pooja@123','6738342235','student','MBA','A','7733243','2026-12-25 12:02:31');
/*!40000 ALTER TABLE `user` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-12-25 13:06:39
