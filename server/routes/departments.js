import { Router } from "express";
import { authMiddleware, roleMiddleware } from "../middleware/auth.js";
import { getAllDepartments, createDepartment, updateDepartment, deleteDepartment } from "../controllers/departmentController.js";

const router = Router();

router.get("/", authMiddleware, getAllDepartments);
router.post("/", authMiddleware, roleMiddleware("ADMIN", "QL_KHOA"), createDepartment);
router.put("/:id", authMiddleware, roleMiddleware("ADMIN", "QL_KHOA"), updateDepartment);
router.delete("/:id", authMiddleware, roleMiddleware("ADMIN", "QL_KHOA"), deleteDepartment);

export default router;
