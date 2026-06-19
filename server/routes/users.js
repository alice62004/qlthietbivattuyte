import { Router } from "express";
import { authMiddleware, roleMiddleware } from "../middleware/auth.js";
import { getAllUsers, getUserById, createUser, updateUser, deactivateUser, activateUser, changeUserRole, deleteUser, getRegistrations, approveRegistration, rejectRegistration } from "../controllers/userController.js";

const router = Router();

router.get("/", authMiddleware, getAllUsers);
router.get("/:id", authMiddleware, getUserById);
router.post("/", authMiddleware, roleMiddleware("ADMIN"), createUser);
router.put("/:id", authMiddleware, updateUser);
router.put("/:id/deactivate", authMiddleware, roleMiddleware("ADMIN"), deactivateUser);
router.put("/:id/activate", authMiddleware, roleMiddleware("ADMIN"), activateUser);
router.put("/:id/role", authMiddleware, roleMiddleware("ADMIN"), changeUserRole);
router.delete("/:id", authMiddleware, roleMiddleware("ADMIN"), deleteUser);

// Quản lý Yêu cầu đăng ký
router.get("/registrations/all", authMiddleware, roleMiddleware("ADMIN"), getRegistrations);
router.post("/registrations/:id/approve", authMiddleware, roleMiddleware("ADMIN"), approveRegistration);
router.post("/registrations/:id/reject", authMiddleware, roleMiddleware("ADMIN"), rejectRegistration);

export default router;
