import { QueryClient, QueryClientProvider } from "@tanstack/react-query";
import { BrowserRouter, Route, Routes, Navigate } from "react-router-dom";
import { Toaster as Sonner } from "@/components/ui/sonner";
import { Toaster } from "@/components/ui/toaster";
import { TooltipProvider } from "@/components/ui/tooltip";
import { AuthProvider, useAuth } from "@/contexts/AuthContext";
import Index from "./pages/Index.tsx";
import NotFound from "./pages/NotFound.tsx";
import LoginPage from "@/components/LoginPage";
import RegisterPage from "@/components/RegisterPage";

// Import tất cả các trang
import DashboardPage from '@/pages/DashboardPage';
import InventoryPage from '@/pages/InventoryPage';
import ImportsPage from '@/pages/ImportsPage';
import ExportsPage from '@/pages/ExportsPage';
import SuppliersPage from '@/pages/SuppliersPage';
import DepartmentsPage from '@/pages/DepartmentsPage';
import RequestsPage from '@/pages/RequestsPage';
import ReturnsPage from '@/pages/ReturnsPage';
import UsersPage from '@/pages/UsersPage';
import NotificationsPage from '@/pages/NotificationsPage';
import ProfilePage from '@/pages/ProfilePage';
import ReportsPage from '@/pages/ReportsPage';

const queryClient = new QueryClient();

// Hộ vệ cho các route công khai (chưa đăng nhập mới vào được, nếu đã đăng nhập thì đẩy về trang chủ)
const PublicRoute = ({ children }: { children: React.ReactNode }) => {
  const { isLoggedIn } = useAuth();
  return isLoggedIn ? <Navigate to="/" replace /> : <>{children}</>;
};

const App = () => (
  <QueryClientProvider client={queryClient}>
    <TooltipProvider>
      <Toaster />
      <Sonner />
      <AuthProvider>
        <BrowserRouter>
          <Routes>
            {/* Route cha quản lý điều hướng và xác thực đăng nhập */}
            <Route path="/" element={<Index />}>
              {/* Các route con tương ứng với từng chức năng */}
              <Route index element={<DashboardPage />} />
              <Route path="dashboard" element={<Navigate to="/" replace />} />
              <Route path="inventory" element={<InventoryPage />} />
              <Route path="imports" element={<ImportsPage />} />
              <Route path="exports" element={<ExportsPage />} />
              <Route path="suppliers" element={<SuppliersPage />} />
              <Route path="departments" element={<DepartmentsPage />} />
              <Route path="requests" element={<RequestsPage />} />
              <Route path="returns" element={<ReturnsPage />} />
              <Route path="reports" element={<ReportsPage />} />
              <Route path="users" element={<UsersPage />} />
              <Route path="notifications" element={<NotificationsPage />} />
              <Route path="profile" element={<ProfilePage />} />
            </Route>
            {/* Route cho Đăng nhập và Đăng ký */}
            <Route path="/login" element={<PublicRoute><LoginPage /></PublicRoute>} />
            <Route path="/register" element={<PublicRoute><RegisterPage /></PublicRoute>} />
            {/* ADD ALL CUSTOM ROUTES ABOVE THE CATCH-ALL "*" ROUTE */}
            <Route path="*" element={<NotFound />} />
          </Routes>
        </BrowserRouter>
      </AuthProvider>
    </TooltipProvider>
  </QueryClientProvider>
);

export default App;
