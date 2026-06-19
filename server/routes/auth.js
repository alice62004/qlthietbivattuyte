import { Router } from "express";
import { authMiddleware } from "../middleware/auth.js";
import { login, logout, changePassword, register, getPublicDepartments } from "../controllers/authController.js";

const router = Router();

router.post("/login", login);
router.post("/register", register);
router.get("/public/departments", getPublicDepartments);
router.post("/logout", authMiddleware, logout);
router.put("/change-password", authMiddleware, changePassword);

export default router;
